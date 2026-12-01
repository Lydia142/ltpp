import greenfoot.*;

public class Worm extends Actor {
    private boolean especial;

    public Worm(boolean esEspecial) {
        this.especial = esEspecial;
        if (this.especial) {
            GreenfootImage imagen = getImage();
            imagen.scale(imagen.getWidth() + 10, imagen.getHeight() + 10);
            setImage(imagen);
        }
    }

    public boolean isEspecial() {
        return especial;
    }

    @Override
    public void act() {
        // Los gusanos esperan estáticos en este ejercicio
    }
}