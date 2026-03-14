package org.maven.practice;



import org.openqa.selenium.By;
import org.openqa.selenium.JavascriptExecutor;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.ui.Select;

public class CartDetails extends BaseClass {
	public void payment() throws InterruptedException {
		driver.findElement(By.xpath("//button[text()='Add to bag']")).click();

		Thread.sleep(3000);   // wait for side cart to open

		WebElement viewBag = driver.findElement(By.xpath("//a[text()='View bag']"));

		JavascriptExecutor js = (JavascriptExecutor) driver;
		js.executeScript("arguments[0].click();", viewBag);
		Thread .sleep(3000);
		
		WebElement num = driver.findElement(By.xpath("//select[starts-with(@id,'select-quantity')]"));

		Select sc = new Select(num);
		sc.selectByValue("2");
		Thread.sleep(2000);
		
		WebElement checkout = driver.findElement(By.xpath("//a[text()='GO TO CHECKOUT']"));

		JavascriptExecutor jse = (JavascriptExecutor) driver;
		jse.executeScript("arguments[0].scrollIntoView(true);", checkout);
		jse.executeScript("arguments[0].click();", checkout);
		
		driver.findElement(By.xpath("//h2[text()='Sign In']")).click();
		
	}
	public WebElement emailvaule(String z) {
		WebElement id=	driver.findElement(By.id("email"));
		id.sendKeys(z);
		return id;
	}
	public WebElement pass(String y) {
		WebElement pass=driver.findElement(By.id("password"));
		pass.sendKeys(y);
		return pass;
	}
	
	

}

