import greenfoot.*;

public class CrabWorld extends World {
    private static final int NUM_GUSANOS = 15;
    private static final int PROBABILIDAD_ESPECIAL = 25;
    private int tiempoRestante = 20;
    private int contadorCiclos = 0;

    public CrabWorld() {
        super(560, 560, 1);
        prepararMundo();
    }

    private void prepararMundo() {
        Crab cangrejo = new Crab();
        addObject(cangrejo, getWidth() / 2, getHeight() / 2);

        for (int i = 0; i < NUM_GUSANOS; i++) {
            int x = Greenfoot.getRandomNumber(getWidth() - 60) + 30;
            int y = Greenfoot.getRandomNumber(getHeight() - 60) + 30;
            boolean esEspecial = Greenfoot.getRandomNumber(100) < PROBABILIDAD_ESPECIAL;
            addObject(new Worm(esEspecial), x, y);
        }

        showText("Tiempo: " + tiempoRestante + "s", 80, 25);
    }

    @Override
    public void act() {
        contadorCiclos++;
        if (contadorCiclos >= 55) {
            tiempoRestante--;
            contadorCiclos = 0;
            showText("Tiempo: " + tiempoRestante + "s", 80, 25);

            if (tiempoRestante <= 0) {
                finJuego("¡TIEMPO AGOTADO! Has perdido.");
            }
        }
    }

    public void anadirTiempo(int segundosExtra) {
        tiempoRestante += segundosExtra;
        showText("Tiempo: " + tiempoRestante + "s", 80, 25);
    }

    public void finJuego(String mensaje) {
        showText(mensaje, getWidth() / 2, getHeight() / 2);
        Greenfoot.stop();
    }
}