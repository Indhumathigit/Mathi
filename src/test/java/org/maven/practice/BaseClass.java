package org.maven.practice;
import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.chrome.ChromeDriver;
import io.github.bonigarcia.wdm.WebDriverManager;

 public class BaseClass {
	static WebDriver driver;
	public void website(){
		WebDriverManager.chromedriver().setup();
		driver=new ChromeDriver();
		}
		public void urlShow() {
			driver.get("https://www.wolfandbadger.com/");
			}
		public void maximize() throws InterruptedException {
			driver.manage().window().maximize();
			Thread.sleep(3000);
			}
		public void login() {
			driver.findElement(By.xpath("//div[@class='relative'][1]")).click();
		}
		public void resigter() {
			driver.findElement(By.xpath("//h2[text()='Register']")).click();
		}
		public WebElement emailinput(String a) {
		WebElement id=	driver.findElement(By.id("email"));
		id.sendKeys(a);
		return id;
		}
		public WebElement firstname(String b) {
			WebElement name=driver.findElement(By.id("first_name"));
			name.sendKeys(b);
			return name;
			}
		public WebElement lastname(String b) {
			WebElement name=driver.findElement(By.id("last_name"));
			name.sendKeys(b);
			return name;
	}
		public WebElement password(String d) {
			WebElement pass=driver.findElement(By.id("password"));
			pass.sendKeys(d);
			return pass;
		}
		public void clicksubmit() {
			driver.findElement(By.xpath("//button[text()='Register']")).click();
			
		}
		
 }
 
		
 
		
	

		

