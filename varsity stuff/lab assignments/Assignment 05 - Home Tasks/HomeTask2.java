import java.util.Scanner;

public class HomeTask2 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        String s = sc.nextLine();

        String result = "";

        // j starts from the end and walks left, it gives us the vowels in reverse order
        int j = s.length() - 1;

        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);

            // indexOf gives -1 when the character is not in "aeiouAEIOU"
            if ("aeiouAEIOU".indexOf(c) >= 0) {

                // take the next vowel that comes from the right side
                while (j >= 0 && "aeiouAEIOU".indexOf(s.charAt(j)) < 0) {
                    j--;
                }

                result = result + s.charAt(j);
                j--;
            } else {
                // consonants, spaces and punctuation stay where they are
                result = result + c;
            }
        }

        System.out.println(result);
    }
}
