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
    }
}
