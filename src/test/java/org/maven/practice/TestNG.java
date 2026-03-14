package org.maven.practice;

import java.util.concurrent.TimeUnit;

import org.testng.annotations.Ignore;
import org.testng.annotations.Test;


public class TestNG extends BaseClass {
	
	@Test(priority=1)
	public void signupvaild() throws InterruptedException {
	    website();
        urlShow();
	    maximize();
		driver.manage().timeouts().implicitlyWait(10,TimeUnit.SECONDS);
		BaseClass b=new BaseClass();
		b.login();
		b.resigter();
		b.emailinput("immathi16@gmail.com");
    	b.firstname("Indhumathi");
    	b.lastname("S");
    	b.password("@Indhumathi1603");
    	b.clicksubmit();
    

	}
	@Test(priority=2)
	public void loginvalid() throws InterruptedException {

	website();
	urlShow();
	maximize();

	driver.manage().timeouts().implicitlyWait(10, TimeUnit.SECONDS);
	LoginPages lp = new LoginPages();
    lp.logincli();
    lp.Sign();
	lp.login("immathi16@gmail.com","@Indhumathi1603");
	lp.sumbit();
	

	}
	@Test(priority=3)
	public void invalidSignInTest() throws InterruptedException {
		website();
		urlShow();
		maximize();
		driver.manage().timeouts().implicitlyWait(10, TimeUnit.SECONDS);
		LoginPages lps = new LoginPages();
		lps.logincli();     // click login icon
	    lps.Sign();         // open sign in tab
	    lps.login("imma@gml.com","Indhumathi@00");  // invalid registered email
	    lps.sumbit();

	}
	@Test(priority=4)
	public void product()throws InterruptedException{
		website();
		urlShow();
		maximize();

	driver.manage().timeouts().implicitlyWait(10, TimeUnit.SECONDS);
	ProductPage pp = new ProductPage();
	pp.searchBrand();
	pp.enterSearchData();
	pp.filterProducts();
	pp.prodetails();
	pp.details();
	}
	@Test(priority=5)
	public void cardpayment() throws InterruptedException {
		CartDetails c=new CartDetails();
		c.payment();
		c.emailvaule("immathi16@gmail.com");
		c.pass("Indhumathi@00");
	}
	
}
	