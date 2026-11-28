package mn.edu.must.sqat;

// ЛАБ 11-ийн ЭХЛЭЛИЙН тестийн багц.
// АНХААР: Энэ багц JaCoCo-гоор Line 100% (Branch 38/41) өгдөг —
// гэхдээ assertion-ууд нь ЗОРИУДААР СУЛ бичигдсэн.
// Таны даалгавар: PIT-ээр амьд үлдсэн мутантуудыг олж,
// тестүүдийг ХҮЧТЭЙ болгож mutation score-ийг өсгөх.

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

class ScholarshipCalculatorTest {

    ScholarshipCalculator calc;

    @BeforeEach
    void setUp() {
        calc = new ScholarshipCalculator();
    }

    // ---- letterGrade: яг зөв үсгэн үнэлгээг шалгах ----

    @Test
    void letterGrade_returnsCorrectGradeForAllRanges() {
        assertEquals("A", calc.letterGrade(95));
        assertEquals("B", calc.letterGrade(85));
        assertEquals("C", calc.letterGrade(75));
        assertEquals("D", calc.letterGrade(65));
        assertEquals("F", calc.letterGrade(30));
    }

    @Test
    void letterGrade_invalidInputs_throw() {
        assertThrows(IllegalArgumentException.class,
                () -> calc.letterGrade(-1));
        assertThrows(IllegalArgumentException.class,
                () -> calc.letterGrade(101));
    }

    // ---- gpa: яг зөв GPA утгыг шалгах ----

    @Test
    void gpa_returnsCorrectAverage() {
        assertEquals(3.5,
                calc.gpa(new double[]{95, 85}), 0.001);

        assertEquals(1.5,
                calc.gpa(new double[]{75, 65}), 0.001);

        assertEquals(0.0,
                calc.gpa(new double[]{40}), 0.001);
    }

    @Test
    void gpa_invalidInputs_throw() {
        assertThrows(IllegalArgumentException.class,
                () -> calc.gpa(null));
        assertThrows(IllegalArgumentException.class,
                () -> calc.gpa(new double[]{}));
    }

    // ---- scholarship: яг зөв тэтгэлгийн хувийг шалгах ----

    @Test
    void scholarship_returnsCorrectPercentage() {
        assertEquals(100, calc.scholarship(3.9, 16, false));
        assertEquals(70, calc.scholarship(3.5, 13, false));
        assertEquals(50, calc.scholarship(3.1, 5, false));
        assertEquals(0, calc.scholarship(2.0, 1, false));
        assertEquals(0, calc.scholarship(4.0, 20, true));
    }

    @Test
    void scholarship_invalidInputs_throw() {
        assertThrows(IllegalArgumentException.class,
                () -> calc.scholarship(4.1, 10, false));
        assertThrows(IllegalArgumentException.class,
                () -> calc.scholarship(3.0, -1, false));
        assertThrows(IllegalArgumentException.class,
                () -> calc.scholarship(-0.1, 10, false));
    }

    // B2 хэсэг

    @Test
    void letterGrade_boundaryValues() {
        assertEquals("A", calc.letterGrade(100));
        assertEquals("A", calc.letterGrade(90));
        assertEquals("B", calc.letterGrade(89.99));
        assertEquals("B", calc.letterGrade(80));
        assertEquals("C", calc.letterGrade(79.99));
        assertEquals("C", calc.letterGrade(70));
        assertEquals("D", calc.letterGrade(69.99));
        assertEquals("D", calc.letterGrade(60));
        assertEquals("F", calc.letterGrade(59.99));
        assertEquals("F", calc.letterGrade(0));
    }

    @Test
    void gpa_calculatesAllGradeCategories() {
        assertEquals(4.0, calc.gpa(new double[]{95}), 0.001);
        assertEquals(3.0, calc.gpa(new double[]{85}), 0.001);
        assertEquals(2.0, calc.gpa(new double[]{75}), 0.001);
        assertEquals(1.0, calc.gpa(new double[]{65}), 0.001);
        assertEquals(0.0, calc.gpa(new double[]{40}), 0.001);
    }

    @Test
    void scholarship_boundaryValues() {
        // 100%-ийн тэтгэлгийн босго
        assertEquals(100, calc.scholarship(3.8, 15, false));

        // GPA болон кредитийн босгын доод утгууд
        assertEquals(70, calc.scholarship(3.79, 15, false));
        assertEquals(70, calc.scholarship(3.8, 14, false));

        // 70%-ийн тэтгэлгийн босго
        assertEquals(70, calc.scholarship(3.4, 12, false));
        assertEquals(50, calc.scholarship(3.4, 11, false));

        // 50%-ийн тэтгэлгийн босго
        assertEquals(50, calc.scholarship(3.0, 0, false));
        assertEquals(0, calc.scholarship(2.99, 0, false));

        // GPA 3.4-өөс бага боловч кредит 12 буюу түүнээс их
        assertEquals(50, calc.scholarship(3.3, 12, false));

        // GPA 3.4 буюу түүнээс их боловч кредит 12-оос бага
        assertEquals(50, calc.scholarship(3.5, 11, false));
    }

    @Test
    void scholarship_acceptsValidInputLimits() {
        assertEquals(0, calc.scholarship(0.0, 0, false));
        assertEquals(50, calc.scholarship(4.0, 0, false));
    }
}
