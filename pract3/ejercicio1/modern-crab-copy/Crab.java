import greenfoot.*;

public class Crab extends Actor {
    private int numOfWorms = 0;

    @Override
    public void act() {
        getWorld().showText(null, getX(), getY());

        move(4);
        if (Greenfoot.isKeyDown("left")) turn(-3);
        if (Greenfoot.isKeyDown("right")) turn(3);

        Worm worm = (Worm) getOneObjectAtOffset(0, 0, Worm.class);
        if (worm != null) {
            numOfWorms++;
            Greenfoot.playSound("eating.wav");
            CrabWorld mundo = (CrabWorld) getWorld();

            if (worm.isEspecial()) {
                mundo.anadirTiempo(5);
            }

            mundo.removeObject(worm);

            if (mundo.getObjects(Worm.class).isEmpty()) {
                mundo.finJuego("¡HAS GANADO! Te comiste todos los gusanos.");
            }
        }

        if (getWorld() != null) {
            getWorld().showText("" + numOfWorms, getX(), getY());
        }
    }
}