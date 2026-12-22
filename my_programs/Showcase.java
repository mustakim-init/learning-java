public class Showcase {
    public static void main(String[] args) {
        byte tiny = 100;
        short small = 32000;
        int normal = 2_000_000_000;      // underscores are legal separators
        long big = 9_000_000_000_000_000_000L;  // note the L
        double price = 19.99;
        char letter = 'Q';
        boolean done = true;
        System.out.println(normal + " " + price + " " + letter + " " + done);
        System.out.println(tiny + " " + small + " " + big);
    }
}