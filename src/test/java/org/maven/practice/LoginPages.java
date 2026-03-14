package org.maven.practice;

import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.FindBy;
import org.openqa.selenium.support.PageFactory;

public class LoginPages extends BaseClass {

	public LoginPages() {

	PageFactory.initElements(driver, this);

	}
	@FindBy(xpath="(//div[@class='relative'])[1]")
	WebElement loginIcon;
	
	@FindBy(xpath="//h2[text()='Sign In']")
	WebElement signInTab;

	@FindBy(xpath = "//input[@type='email']")
	WebElement email;

	@FindBy(xpath = "//input[@type='password']")
	WebElement password;

	@FindBy(xpath = "//button[@type='submit']")
	WebElement signInBtn;
	
	public void logincli() {
		loginIcon.click();
	}
	public void Sign() {
		signInTab.click();
		}

	public void login(String user, String pass) {

	email.sendKeys(user);
	password.sendKeys(pass); 
	}
	public void sumbit() {
	signInBtn.click();
	
	

	}

	}

