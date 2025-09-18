# polynomial.py
class Polynomial:
    def __init__(self, coefficients=None):
        # coefficients = [a0, a1, a2,...] para a0 + a1*x + a2*x^2 ...
        self.coefficients = coefficients if coefficients else []

    def add(self, other):
        length = max(len(self.coefficients), len(other.coefficients))
        result = [0] * length
        for i in range(length):
            a = self.coefficients[i] if i < len(self.coefficients) else 0
            b = other.coefficients[i] if i < len(other.coefficients) else 0
            result[i] = a + b
        return Polynomial(result)

    def subtract(self, other):
        length = max(len(self.coefficients), len(other.coefficients))
        result = [0] * length
        for i in range(length):
            a = self.coefficients[i] if i < len(self.coefficients) else 0
            b = other.coefficients[i] if i < len(other.coefficients) else 0
            result[i] = a - b
        return Polynomial(result)

    def __str__(self):
        if not self.coefficients:
            return "0"
        terms = []
        for i, coef in enumerate(self.coefficients):
            if coef != 0:
                if i == 0:
                    terms.append(f"{coef}")
                elif i == 1:
                    terms.append(f"{coef}x")
                else:
                    terms.append(f"{coef}x^{i}")
        return " + ".join(terms) if terms else "0"