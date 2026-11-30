"""Painel do Nothic: liga e desliga a mesa (nothic.py) e o túnel da Cloudflare, sem terminal.

Dois cliques neste arquivo abrem o painel (.pyw roda sem a janela preta do terminal).
Fechar o painel desliga a mesa e o túnel; a mesa grava a campanha antes de sair.

    py Nothic.pyw --porta 8770   -> outra porta (a padrão é 8765)
"""
import os, queue, re, shutil, subprocess, sys, threading, tkinter as tk, webbrowser

PASTA = os.path.dirname(os.path.abspath(__file__))
PORTA = int(sys.argv[sys.argv.index('--porta') + 1]) if '--porta' in sys.argv else 8765
SEM_JANELA = getattr(subprocess, 'CREATE_NO_WINDOW', 0)
PY = os.path.join(os.path.dirname(sys.executable), 'python.exe')
PY = PY if os.path.exists(PY) else sys.executable
CLOUDFLARED = shutil.which('cloudflared') or next((c for c in (r'C:\Program Files (x86)\cloudflared\cloudflared.exe',
                                                               r'C:\Program Files\cloudflared\cloudflared.exe') if os.path.exists(c)), None)
BG, PAINEL, TINTA, APAGADO, OURO, VERDE, VERMELHO = '#141217', '#1f1c24', '#ece6dc', '#8d8696', '#d4a24c', '#7fd18f', '#e0735a'


class Painel:
    def __init__(self, raiz):
        self.raiz, self.fila = raiz, queue.Queue()
        self.mesa = self.tunel = None
        self.gm = self.monTT = self.endereco = ''
        raiz.title('Nothic'); raiz.configure(bg=BG, padx=18, pady=14); raiz.resizable(False, False)
        tk.Label(raiz, text='Nothic', font=('Georgia', 20, 'bold'), fg=OURO, bg=BG).grid(row=0, column=0, columnspan=3, sticky='w')

        self.est_mesa, self.bt_mesa = self.linha(1, 'Mesa', self.alternar_mesa)
        self.est_tunel, self.bt_tunel = self.linha(2, 'Túnel (jogadores de fora)', self.alternar_tunel)
        if not CLOUDFLARED:
            self.est_tunel.config(text='cloudflared não instalado', fg=APAGADO); self.bt_tunel.config(state='disabled')

        self.links = {}
        for i, (k, rot) in enumerate((('gm', 'Mestre (mesa)'), ('montt', 'Mestre (MonTT)'), ('jog', 'Jogadores'))):
            tk.Label(raiz, text=rot, fg=APAGADO, bg=BG, font=('Segoe UI', 9)).grid(row=3 + i * 2, column=0, columnspan=3, sticky='w', pady=(10 if i == 0 else 4, 0))
            v = tk.StringVar(); self.links[k] = v
            tk.Entry(raiz, textvariable=v, width=58, state='readonly', readonlybackground=PAINEL, fg=TINTA, relief='flat', font=('Consolas', 9)).grid(row=4 + i * 2, column=0, ipady=4, sticky='we')
            self.botao(raiz, 'Copiar', lambda v=v: self.copiar(v.get())).grid(row=4 + i * 2, column=1, padx=(6, 0))
            self.botao(raiz, 'Abrir', lambda v=v: v.get() and webbrowser.open(v.get())).grid(row=4 + i * 2, column=2, padx=(4, 0))
        tk.Label(raiz, text='O link do mestre é segredo: só os jogadores recebem o deles (troque "SeuNome" pelo nome de cada um).',
                 fg=APAGADO, bg=BG, font=('Segoe UI', 8), wraplength=520, justify='left').grid(row=9, column=0, columnspan=3, sticky='w', pady=(6, 0))

        self.log = tk.Text(raiz, height=7, width=72, bg=PAINEL, fg=APAGADO, relief='flat', font=('Consolas', 8), state='disabled')
        self.log.grid(row=10, column=0, columnspan=3, pady=(12, 0), sticky='we')
        self.atualizar_links()
        raiz.protocol('WM_DELETE_WINDOW', self.fechar)
        raiz.after(100, self.ler_fila)
        self.alternar_mesa()                       # abrir o painel já liga a mesa

    def botao(self, pai, texto, cmd):
        return tk.Button(pai, text=texto, command=cmd, bg=PAINEL, fg=TINTA, activebackground='#2c2833', activeforeground=TINTA,
                         relief='flat', padx=10, pady=3, cursor='hand2')

    def linha(self, r, rotulo, cmd):
        f = tk.Frame(self.raiz, bg=BG); f.grid(row=r, column=0, columnspan=3, sticky='we', pady=(8, 0))
        tk.Label(f, text=rotulo, fg=TINTA, bg=BG, font=('Segoe UI', 11), width=24, anchor='w').pack(side='left')
        est = tk.Label(f, text='● desligado', fg=APAGADO, bg=BG, font=('Segoe UI', 10), width=22, anchor='w'); est.pack(side='left')
        bt = self.botao(f, 'Ligar', cmd); bt.config(width=9); bt.pack(side='right')
        return est, bt

    # ---- processos: cada um tem uma thread que lê a saída e manda as linhas para a fila (o tkinter só mexe na tela daqui)
    def iniciar(self, nome, cmd):
        env = dict(os.environ, PYTHONIOENCODING='utf-8')
        p = subprocess.Popen(cmd, cwd=PASTA, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                             creationflags=SEM_JANELA, text=True, encoding='utf-8', errors='replace', bufsize=1)
        def ler():
            for l in p.stdout: self.fila.put((nome, l.rstrip()))
            self.fila.put((nome, None))           # acabou a saída: o processo saiu
        threading.Thread(target=ler, daemon=True).start()
        return p

    def alternar_mesa(self):
        if self.mesa:
            self.est_mesa.config(text='● desligando…', fg=OURO); self.bt_mesa.config(state='disabled')
            parar(self.mesa, fechar_stdin=True); return
        self.mesa = self.iniciar('mesa', [PY, '-u', 'nothic.py', '--painel', '--porta', str(PORTA)])
        self.est_mesa.config(text='● ligando…', fg=OURO); self.bt_mesa.config(text='Desligar')

    def alternar_tunel(self):
        if self.tunel:
            parar(self.tunel); return
        self.tunel = self.iniciar('tunel', [CLOUDFLARED, 'tunnel', '--no-autoupdate', '--url', f'http://localhost:{PORTA}'])
        self.est_tunel.config(text='● abrindo…', fg=OURO); self.bt_tunel.config(text='Fechar')

    def ler_fila(self):
        while not self.fila.empty():
            nome, l = self.fila.get()
            if l is None: self.saiu(nome); continue
            if nome == 'mesa':
                self.escrever(l)
                if 'Mestre (mesa):' in l: self.gm = l.split()[-1]
                if 'Mestre (MonTT):' in l: self.monTT = l.split()[-1]
                if 'Jogadores:' in l: self.est_mesa.config(text=f'● ligada (porta {PORTA})', fg=VERDE)
            else:
                m = re.search(r'https://[a-z0-9-]+\.trycloudflare\.com', l)
                if m: self.endereco = m.group(0); self.est_tunel.config(text='● aberto', fg=VERDE); self.escrever('túnel: ' + self.endereco)
                elif re.search(r'\bERR\b|error', l, re.I): self.escrever('túnel: ' + l[-160:])
            self.atualizar_links()
        self.raiz.after(100, self.ler_fila)

    def saiu(self, nome):
        if nome == 'mesa':
            self.mesa, self.gm, self.monTT = None, '', ''
            self.est_mesa.config(text='● desligada', fg=APAGADO); self.bt_mesa.config(text='Ligar', state='normal')
        else:
            self.tunel, self.endereco = None, ''
            self.est_tunel.config(text='● fechado', fg=APAGADO); self.bt_tunel.config(text='Ligar')
            self.escrever('túnel fechado')
        self.atualizar_links()

    def atualizar_links(self):
        base = self.endereco or f'http://localhost:{PORTA}'
        self.links['gm'].set(self.gm); self.links['montt'].set(self.monTT)
        self.links['jog'].set(f'{base}/nothic.html?p=SeuNome' if self.mesa else '')

    def escrever(self, t):
        self.log.config(state='normal'); self.log.insert('end', t + '\n'); self.log.see('end'); self.log.config(state='disabled')

    def copiar(self, t):
        if t: self.raiz.clipboard_clear(); self.raiz.clipboard_append(t)

    def fechar(self):
        for p, stdin in ((self.tunel, False), (self.mesa, True)):
            if p: parar(p, fechar_stdin=stdin); p.wait(timeout=8)
        self.raiz.destroy()


def parar(p, fechar_stdin=False):
    """A mesa sai sozinha quando o stdin fecha (e grava antes); o túnel e quem não responder levam terminate."""
    if fechar_stdin:
        try: p.stdin.close()
        except OSError: pass
        threading.Timer(6, lambda: p.poll() is None and p.terminate()).start()
    else:
        p.terminate()


if __name__ == '__main__':
    Painel(tk.Tk())
    tk.mainloop()
