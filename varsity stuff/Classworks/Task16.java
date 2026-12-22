public class Task16{
  public static void main(String [] args){
    String text = "   Hey there how are you?   ";
    String text2 = "";
    int startIdx = 0;
    int endIdx = 0;
    for (int i=0;i<text.length();i++){
      if (text.charAt(i)!=' '){
        startIdx = i;
        break;
      }
    }
    for (int i=text.length()-1;i>=0;i--){
      if (text.charAt(i)!=' '){
        endIdx = i;
        break;
      }
    }
    for (int i=startIdx;i<=endIdx;i++){
      text2+=text.charAt(i);
    }
    System.out.println(text2);
  }
}