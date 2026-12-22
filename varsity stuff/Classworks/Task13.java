public class Task13{
  public static void main(String [] args){
    String s = "hello world & HELLO WORLD";
    int k = 4;
    String output = "";
    for (int i=0;i<s.length();i++){
      char c = s.charAt(i);
      int d = (int) c;
      if (d>='a' && d<='z'){
        d = d+k;
        if (d>122){d = d%123+97;}
      }
      else if (d>='A' && d<='Z'){
        d = d+k;
        if (d>90){d = d%91+65;}
      }
      output += (char) d;
    }
    System.out.println(output);
  }
}