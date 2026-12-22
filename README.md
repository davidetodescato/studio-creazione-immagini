# Studio Creazione Immagini

**Come nasce un set di creative per Meta Ads, dal brief al set finito, raccontato da un ufficio in pixel art.**

<p>
  <a href="https://davidetodescato.github.io/studio-creazione-immagini/"><b>▶ Guarda la simulazione dal vivo</b></a>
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
| **17** | figure al lavoro: gli agenti, ognuno col suo ruolo, e nove apprendisti che dipingono il set in un solo lotto |
| **2** | momenti in cui decido io: approvo idee e testi, poi valido il set finale |
| **8** | controlli automatici: script senza AI, in pochi secondi e a costo zero |
| **13** | passi, divisi in sette linee: brief, strategia, idea, testi, grafica, produzione, consegna |

## Cosa vedi

- **La Regia** studia il cliente e legge i KPI delle ultime campagne.
- **Lo stratega** decide a chi parlare, con quale direzione e con quali parole.
- **L'art director** guida il copywriter e il designer.
- **La «polizia dei contenuti»** controlla testi e immagini con gli script, insieme al controllo dell'italiano.
- **Gli apprendisti** dipingono il set, tutti insieme in un solo lotto.

Prima di lavorare, ogni reparto legge quello che lo Studio sa già: le regole del mestiere, il cassetto del cliente, il magazzino delle winner e il mio gusto. A fine giro ci scrive quello che ha imparato, così il set successivo parte più avanti:

- i testi che approvo entrano nella banca del cliente;
- le creative approvate e quelle scartate finiscono nel mio gusto, con il motivo;
- un errore che si può misurare diventa un nuovo script di controllo.

<img src="docs/copertina.png" alt="La testata della pagina con i numeri del flusso" width="100%">

## Come risparmia token

Un sistema con tanti agenti consuma molti più token di una chat: Anthropic stima circa [quindici volte tanto](https://www.anthropic.com/engineering/multi-agent-research-system). Per questo lo Studio segue poche regole, e la bottega le fa vedere mentre lavora:

- **una fase, una chat:** a fine strategia, dopo i testi validati e prima della produzione la Regia scrive `STATO.md` e riparte da lì in una chat nuova;
- **resoconti di una riga:** chi consegna lascia il lavoro nel cassetto del set e alla Regia dice una riga sola;
- **un controllo per tutto il set**, mai uno per creativa, e **un solo giro di correzione**, solo su chi non passa;
- **un solo lotto in produzione:** le 10 immagini partono insieme, in una chiamata;
- **il lavoro meccanico è uno script:** controlli, abbinamenti e rinomina dei file non spendono token.

Sul tabellone, la casella blu **Memoria della Regia** mostra quanti token tiene in memoria la chat che dirige il set. Sale di poco a ogni consegna e torna giù quando la fase si chiude in `STATO.md`. I numeri sono una stima del set di esempio.

## Come si usa

**Online:** apri la [simulazione](https://davidetodescato.github.io/studio-creazione-immagini/) e premi **Via**. Il resto gira da solo.

Durante il replay puoi:

- mettere in **pausa**, cambiare velocità (0,5× – 4×) o **ricominciare**;
- **saltare l'inizio** e andare dritto al lavoro;
- cliccare su una scrivania per aprire la **tessera** di quell'agente: cosa fa, cosa produce, quali skill usa;
- scegliere il **motore** delle immagini (Higgsfield o API OpenAI) e vedere come cambia il costo del set;
- seguire il **registro dell'ufficio**: ogni riga è un'azione del flusso vero;
- aprire **Come risparmia token**, in fondo alla pagina, per le regole che tengono leggero il flusso.

**In locale:** scarica `index.html` e aprilo nel browser. Non serve installare niente.

## Come è fatto

Un solo file HTML con CSS e JavaScript scritti a mano. Niente librerie, servizi esterni, cookie o statistiche. La scena isometrica è disegnata in pixel art direttamente nel browser.

## Chi sono

Sono **Davide Todescato**, creative strategist per Meta Ads. Scelgo gli angle, scrivo i testi e curo le creative per clienti B2C e B2B, e ho costruito questo Studio per produrre le immagini più in fretta senza perdere il controllo sul risultato.

Il mio lavoro, con i risultati delle campagne, è nel **[portfolio](https://davidetodescato.github.io/portfolio/)**.
