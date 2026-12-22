public class Task12{
  public static void main(String [] args){
    String s = new String("hello world!");
    for (int i=0;i<s.length();i++){
      char c = s.charAt(i);
      int d = (int) c;
      if (d>=(int) 'a' && d<= (int)'z'){
        d = d-32;
      }
      System.out.print((char) d);
    }
  }
}