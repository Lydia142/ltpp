import greenfoot.*;

public class CrabWorld extends World {
    private int puntosCangrejo = 0;
    private int puntosLangosta = 0;

    public CrabWorld() {
        super(560, 560, 1);
        prepararMundo();
    }

    private void prepararMundo() {
        addObject(new Crab(), getWidth() / 2, getHeight() / 2);
        addObject(new Lobster(), 80, 80);
        addObject(new Whale(), getWidth() - 80, getHeight() - 80);

        for (int i = 0; i < 15; i++) {
            int x = Greenfoot.getRandomNumber(getWidth() - 60) + 30;
            int y = Greenfoot.getRandomNumber(getHeight() - 60) + 30;
            boolean esEspecial = Greenfoot.getRandomNumber(100) < 30;
            addObject(new Worm(esEspecial), x, y);
        }
        actualizarMarcador();
    }

    public void sumarPuntoCangrejo() {
        puntosCangrejo++;
        actualizarMarcador();
        comprobarSiQuedanGusanos();
    }

    public void sumarPuntoLangosta() {
        puntosLangosta++;
        actualizarMarcador();
        comprobarSiQuedanGusanos();
    }

    private void actualizarMarcador() {
        showText("Cangrejo: " + puntosCangrejo + "  |  Langosta: " + puntosLangosta, getWidth() / 2, 20);
    }

    public void comprobarSiQuedanGusanos() {
        if (getObjects(Worm.class).isEmpty()) {
            if (puntosCangrejo > puntosLangosta) {
                finalizarPartida("¡FIN! Gana el Cangrejo (" + puntosCangrejo + " a " + puntosLangosta + ")");
            } else if (puntosLangosta > puntosCangrejo) {
                finalizarPartida("¡FIN! Gana la Langosta (" + puntosLangosta + " a " + puntosCangrejo + ")");
            } else {
                finalizarPartida("¡FIN! Empate técnico (" + puntosCangrejo + " a " + puntosLangosta + ")");
            }
        }
    }

    public void finalizarPartida(String mensaje) {
        showText(mensaje, getWidth() / 2, getHeight() / 2);
        Greenfoot.stop();
    }
}