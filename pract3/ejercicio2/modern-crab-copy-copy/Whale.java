import greenfoot.*;

public class Whale extends Actor {
    @Override
    public void act() {
        move(3);
        if (Greenfoot.getRandomNumber(100) < 8) {
            turn(Greenfoot.getRandomNumber(90) - 45);
        }
        if (getX() <= 15 || getX() >= getWorld().getWidth() - 15) turn(180);
        if (getY() <= 15 || getY() >= getWorld().getHeight() - 15) turn(180);

        CrabWorld mundo = (CrabWorld) getWorld();

        Actor worm = getOneObjectAtOffset(0, 0, Worm.class);
        if (worm != null) {
            mundo.removeObject(worm);
            crecer();
            mundo.comprobarSiQuedanGusanos();
        }

        Actor lobster = getOneObjectAtOffset(0, 0, Lobster.class);
        if (lobster != null) {
            Greenfoot.playSound("eating.wav");
            mundo.removeObject(lobster);
            crecer();
        }

        Actor crab = getOneObjectAtOffset(0, 0, Crab.class);
        if (crab != null) {
            Greenfoot.playSound("eating.wav");
            mundo.removeObject(crab);
            mundo.finalizarPartida("¡GANA LA BALLENA! Se comió al cangrejo.");
        }
    }

    private void crecer() {
        GreenfootImage img = getImage();
        img.scale((int)(img.getWidth() * 1.15), (int)(img.getHeight() * 1.15));
        setImage(img);
    }
}