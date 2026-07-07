class mobile{
    String brand;
    String color;
    int price;

mobile(String brand,String color,int price){
    this.brand = brand;
    this.color = color;
    this.price = price;
}
mobile(String brand,String color){
    this.brand = brand;
    this.color = color;
}
mobile(String brand){
    this.brand = brand;
}
    

void display(){
    System.out.println(brand);
    System.out.println(color);
    System.out.println(price);
}
}
public class main
{
    public static void main(String[] args){
        mobile x = new mobile("vivo","white",60000);
        x.display();
        mobile y = new mobile("vivo","white");
        y.display();
        mobile z = new mobile("vivo");
        z.display();
    }
    
}