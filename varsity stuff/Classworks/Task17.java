public class Task17{
  public static void main(String [] args){
    String text = "hey there how are you?";
    String k = "here";
    boolean contain = false;
    for(int i=0;i<text.length();i++){
      if(k.charAt(0)==text.charAt(i)){
        boolean found = true;
        for(int j=1;j<k.length();j++){
          if(text.charAt(i+j)!=k.charAt(j)){
            found = false;
            break;
          }
        }
        contain = found;
        if(contain){
          break;
        }
      }
    }
    System.out.println(contain);
  }
}