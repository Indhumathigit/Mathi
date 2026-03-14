package org.maven.practice;

import org.openqa.selenium.By;
import org.openqa.selenium.JavascriptExecutor;
import org.openqa.selenium.Keys;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.interactions.Actions;
import org.openqa.selenium.support.ui.Select;
import org.testng.Assert;

public class ProductPage extends BaseClass{
	public void searchBrand() {
		
		driver.findElement(By.xpath("//button[text()='Search']")).click();
		}
	public void enterSearchData() {

	driver.findElement(By.id("search")).sendKeys("Rejected Hearts Club" + Keys.ENTER);
	}
		public void filterProducts() throws InterruptedException {
			JavascriptExecutor js = (JavascriptExecutor) driver;

			// Click Shop by
			WebElement shop = driver.findElement(By.id("Shop by"));
			js.executeScript("arguments[0].scrollIntoView(true);", shop);
			js.executeScript("arguments[0].click();", shop);

			Thread.sleep(1000);

			// Click Women
			WebElement women = driver.findElement(By.xpath("(//span[text()='Women'])[2]"));
			js.executeScript("arguments[0].click();", women);

			Thread.sleep(1000);

			// Click Jewellery
			WebElement jewel = driver.findElement(By.xpath("(//span[text()='Jewellery'])[1]"));
			js.executeScript("arguments[0].click();", jewel);
			
			WebElement necklace = driver.findElement(By.xpath("//span[text()='Rings'][1]"));
			js.executeScript("arguments[0].click();", necklace);

			Thread.sleep(1000);
			
			// Click Stacking Rings
			WebElement stacking = driver.findElement(By.xpath("//span[text()='Stacking Rings'][1]"));
			js.executeScript("arguments[0].click();", stacking);
			}
		public void prodetails() {
			driver.findElement(By.xpath("//p[text()='Green Onyx Healing Rose Gold Stack Ring']")).click();
			
		}
		public void details() throws InterruptedException {
		String ProductName=	driver.findElement(By.xpath("//h1[text()='Green Onyx Healing Rose Gold Stack Ring']")).getText();
		System.out.println("product name:"+ProductName);
		String Price=driver.findElement(By.xpath("//strong[text()='$']")).getText();	
		System.out.println("price:"+Price);
		Thread.sleep(2000);
     	String Brandname=driver.findElement(By.xpath("//p[text()='By']")).getText();
	    System.out.println("Brandname:"+Brandname);
		
	    WebElement color = driver.findElement(By.xpath("//a[@title='Silver / Black']"));

	    JavascriptExecutor js = (JavascriptExecutor) driver;
	    js.executeScript("arguments[0].click();", color);
	    Thread.sleep(2000);
	
		WebElement size=driver.findElement(By.id("size-select"));
		size.click();
    	Select s=new Select(size);
		s.selectByIndex(2);
		
		String stock=driver.findElement(By.xpath("//p[contains(text(),'Low Stock')]")).getText();
		System.out.println("avaiable stock:"+stock);
		Assert.assertTrue(stock.contains("Low Stock"));
		
		
		
		}
}
		
		
	
		
		
		
		
		
		
			
 		 
	

		

	

	


