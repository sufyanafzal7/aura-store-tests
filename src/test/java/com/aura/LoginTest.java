import org.junit.jupiter.api.*;
import org.openqa.selenium.*;
import org.openqa.selenium.chrome.ChromeDriver;

public class LoginTest {
    private WebDriver driver;

    @BeforeEach
    public void setUp() {
        driver = new ChromeDriver();
        driver.get(System.getProperty("app.url", "http://98.87.167.56/auth"));
    }

    @Test
    public void testLoginPageLoads() {
        WebElement form = driver.findElement(By.id("login-form"));
        Assertions.assertTrue(form.isDisplayed());
    }

    @AfterEach
    public void tearDown() {
        driver.quit();
    }
}
