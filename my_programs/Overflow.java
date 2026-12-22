public class Overflow {
    public static void main(String[] args) {
        int max = 2_147_483_647;   // int's exact maximum
        System.out.println("before: " + max);
        max = max + 1;
        System.out.println("after:  " + max);
        long ok = 3_000_000_000L;
        System.out.println("long:   " + ok);
    }
}