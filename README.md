# Studio Creazione Immagini

**Come nasce un set di creative per Meta Ads, dal brief al set finito, raccontato da un ufficio in pixel art.**

<p>
  <a href="https://davidetodescato.github.io/studio-creazione-immagini/"><b>▶ Guarda la simulazione dal vivo</b></a>
  &nbsp;·&nbsp;
  <a href="https://davidetodescato.github.io/studio-creazione-immagini/sala-macchine.html"><b>⚙ Sala macchine: il conto dei token</b></a>
  &nbsp;·&nbsp;
  <a href="https://davidetodescato.github.io/portfolio/">Portfolio</a>
</p>

![Anteprima: gli agenti si passano il lavoro nell'ufficio in pixel art](docs/anteprima.gif)

---

## Cos'è

È la simulazione del sistema multi-agente che ho progettato su Claude Code per produrre immagini pubblicitarie, per lanciare nuove campagne o per il refresh creativo di quelle che girano già.

Il replay segue un set di esempio: **10 creative per un centro acustico, per il Black Friday**. Parte dalla mia richiesta e arriva al set consegnato. Le creative vere non si vedono: qui conta il processo.

| | |
|---|---|
| **17** | agenti al lavoro, ognuno con il suo ruolo |
| **2** | momenti in cui decido io: approvo idee e testi, poi valido il set finale |
| **8** | controlli automatici: script senza AI, in pochi secondi e a costo zero |
| **13** | passi, divisi in sette linee: brief, strategia, idea, testi, grafica, produzione, consegna |

## Cosa vedi

- **La Regia** studia il cliente e legge i KPI delle ultime campagne.
- **Lo stratega** decide a chi parlare, con quale direzione e con quali parole.
- **L'art director** guida il copywriter e il designer.
- **La «polizia dei contenuti»** controlla testi e immagini con gli script, insieme al controllo dell'italiano.
- **Gli apprendisti** dipingono il set.

Prima di lavorare, ogni reparto legge quello che lo Studio sa già: le regole del mestiere, il cassetto del cliente, il magazzino delle winner e il mio gusto. A fine giro ci scrive quello che ha imparato, così il set successivo parte più avanti:

- i testi che approvo entrano nella banca del cliente;
- le creative approvate e quelle scartate finiscono nel mio gusto, con il motivo;
- un errore che si può misurare diventa un nuovo script di controllo.

<img src="docs/copertina.png" alt="La testata della pagina con i numeri del flusso" width="100%">

## Come si usa

**Online:** apri la [simulazione](https://davidetodescato.github.io/studio-creazione-immagini/) e premi **Via**. Il resto gira da solo.

Durante il replay puoi:

- mettere in **pausa**, cambiare velocità (0,5× – 4×) o **ricominciare**;
- **saltare l'inizio** e andare dritto al lavoro;
- cliccare su una scrivania per aprire la **tessera** di quell'agente: cosa fa, cosa produce, quali skill usa;
- scegliere il **motore** delle immagini (Higgsfield o API OpenAI) e vedere come cambia il costo del set;
- seguire il **registro dell'ufficio**: ogni riga è un'azione del flusso vero.

**In locale:** scarica `index.html` e aprilo nel browser. Non serve installare niente.

## Sala macchine

Un sistema a più agenti consuma circa 15 volte i token di una chat, e il flusso di produzione ne lanciava 52 per un set, con la Regia arrivata a 366 mila token di contesto. La [sala macchine](sala-macchine.html) mostra dove finivano quei token e cinque interventi, presi dalle linee guida di Anthropic sui sistemi multi-agente, che nel modello li riducono di circa l'88%:

1. **un controllore per lotto di 5 creative**, invece di uno per creativa;
2. **le fasi meccaniche a script**, a zero token;
3. **resoconti di una riga**: il verdetto completo va su file;
4. **ricontrollo solo dei NON PASSA**, un giro al massimo;
5. **una sessione nuova per fase**, che riparte da `STATO.md`.

Le leve si accendono una per volta, per vedere quanto vale ciascuna.

Per i numeri veri c'è `strumenti/conta-token.py`: legge le trascrizioni di Claude Code e conta i token di ogni agente, cache compresa, e segnala i resoconti troppo lunghi. Gira in locale, senza librerie.

```bash
python3 strumenti/conta-token.py ~/.claude/projects/<progetto> --ultima --json W49.json
```

```bash
python3 strumenti/conta-token.py --confronta W48.json W49.json
```

## Come è fatto

Un solo file HTML con CSS e JavaScript scritti a mano. Niente librerie, servizi esterni, cookie o statistiche. La scena isometrica è disegnata in pixel art direttamente nel browser.

## Chi sono

Sono **Davide Todescato**, creative strategist per Meta Ads. Scelgo gli angle, scrivo i testi e curo le creative per clienti B2C e B2B, e ho costruito questo Studio per produrre le immagini più in fretta senza perdere il controllo sul risultato.

Il mio lavoro, con i risultati delle campagne, è nel **[portfolio](https://davidetodescato.github.io/portfolio/)**.
