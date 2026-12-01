import greenfoot.*;

public class Crab extends Actor {
    @Override
    public void act() {
        move(4);
        if (Greenfoot.isKeyDown("left")) turn(-3);
        if (Greenfoot.isKeyDown("right")) turn(3);

        Actor worm = getOneObjectAtOffset(0, 0, Worm.class);
        if (worm != null) {
            Greenfoot.playSound("eating.wav");
            CrabWorld mundo = (CrabWorld) getWorld();
            mundo.removeObject(worm);
            mundo.sumarPuntoCangrejo();
        }
    }
}