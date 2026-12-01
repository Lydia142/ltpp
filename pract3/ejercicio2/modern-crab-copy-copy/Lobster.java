import greenfoot.*;

public class Lobster extends Actor {
    @Override
    public void act() {
        move(4);
        if (Greenfoot.getRandomNumber(100) < 10) {
            turn(Greenfoot.getRandomNumber(90) - 45);
        }
        if (getX() <= 10 || getX() >= getWorld().getWidth() - 10) turn(180);
        if (getY() <= 10 || getY() >= getWorld().getHeight() - 10) turn(180);

        CrabWorld mundo = (CrabWorld) getWorld();

        Actor worm = getOneObjectAtOffset(0, 0, Worm.class);
        if (worm != null) {
            Greenfoot.playSound("eating.wav");
            mundo.removeObject(worm);
            mundo.sumarPuntoLangosta();
        }

        Actor crab = getOneObjectAtOffset(0, 0, Crab.class);
        if (crab != null) {
            mundo.removeObject(crab);
            Greenfoot.playSound("eating.wav");
            mundo.finalizarPartida("¡GANA LA LANGOSTA! Se comió al cangrejo.");
        }
    }
}