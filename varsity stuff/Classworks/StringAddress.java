public class StringAddress {
    public static void main(String[] args) {
        String str1 = new String("Hello");
        String str2 = new String("Hello");
       
        
        String address1 = Integer.toHexString(System.identityHashCode(str1));
        String address2 = Integer.toHexString(System.identityHashCode(str2));

        System.out.println("str1 pseudo-address: 0x" + address1);
        System.out.println("str2 pseudo-address: 0x" + address2);
        
        str1 = str1 + str2;
        
        address1 = Integer.toHexString(System.identityHashCode(str1));
        address2 = Integer.toHexString(System.identityHashCode(str2));

        System.out.println("str1 pseudo-address: 0x" + address1);
        System.out.println("str2 pseudo-address: 0x" + address2);
    }
}
