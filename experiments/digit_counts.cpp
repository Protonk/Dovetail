// Optional exact GMP replay of decimal comparisons on Stein's curve.
// Compile with: clang++ -std=c++17 -O2 digit_counts.cpp -lgmpxx -lgmp
#include <gmpxx.h>

#include <algorithm>
#include <array>
#include <iostream>
#include <stdexcept>
#include <string>

struct Point {
    mpq_class x, y;
    bool infinity = false;
};

const Point O{0, 0, true};

void require(bool condition, const std::string& message) {
    if (!condition) {
        throw std::runtime_error(message);
    }
}

Point negate(const Point& point) {
    if (point.infinity) {
        return point;
    }
    return {point.x, -point.y - point.x};
}

// Addition on y^2+xy=x^3-x^2-79x+289.
Point add(const Point& p, const Point& q) {
    if (p.infinity) {
        return q;
    }
    if (q.infinity) {
        return p;
    }
    if (p.x == q.x && p.y + q.y == -p.x) {
        return O;
    }
    mpq_class slope;
    if (p.x == q.x) {
        slope = (3*p.x*p.x - 2*p.x - 79 - p.y)/(2*p.y + p.x);
    } else {
        slope = (p.y - q.y)/(p.x - q.x);
    }
    mpq_class x = slope*(slope + 1) + 1 - p.x - q.x;
    mpq_class y = slope*(p.x - x) - p.y - x;
    return {x, y};
}

Point multiply(int n, const Point& point) {
    if (n < 0) {
        return multiply(-n, negate(point));
    }
    if (n == 0) {
        return O;
    }
    if (n == 1) {
        return point;
    }
    Point half = multiply(n/2, point);
    Point twice = add(half, half);
    return n%2 == 0 ? twice : add(twice, point);
}

bool on_curve(const Point& point) {
    if (point.infinity) {
        return true;
    }
    // The reduced coordinate denominators are b^2 and b^3.
    // Check the cleared equation using integers, without rational-normalizing
    // intermediate expressions with several million digits.
    const mpz_class x = point.x.get_num();
    const mpz_class y = point.y.get_num();
    const mpz_class b2 = point.x.get_den();
    mpz_class b;
    mpz_sqrt(b.get_mpz_t(), b2.get_mpz_t());
    if (b*b != b2 || b*b2 != point.y.get_den()) {
        return false;
    }
    const mpz_class b4 = b2*b2;
    return y*y + x*y*b == x*x*x - x*x*b2 - 79*x*b4 + 289*b4*b2;
}

std::size_t digits(const Point& point) {
    if (point.infinity) {
        return 1;
    }
    const mpz_class a = abs(point.x.get_num());
    const mpz_class b = point.x.get_den();
    // mpz_sizeinbase may overcount nonbinary bases by one.
    return std::max(a, b).get_str(10).size();
}

using Triple = std::array<std::size_t, 3>;

Triple neighbours(const Point& centre, const Point& step) {
    Point left = add(centre, step);
    Point right = add(centre, negate(step));
    require(on_curve(left) && on_curve(centre) && on_curve(right),
            "a translated point failed the curve equation");
    return {digits(left), digits(centre), digits(right)};
}

void print_triple(const std::string& name, const Triple& counts) {
    std::cout << name << ": " << counts[0] << ' ' << counts[1]
              << ' ' << counts[2] << std::endl;
}

void check_triple(const std::string& name, const Point& centre,
                  const Point& step, const Triple& expected) {
    const Triple counts = neighbours(centre, step);
    print_triple(name, counts);
    require(counts == expected, name + " differs from the printed decimal triple");
    require(counts[0] > counts[1] && counts[2] > counts[1],
            name + " has no strict centre minimum");
}

void check_zero_code(const Point& step, int scale) {
    // X=R and k=0 has m=1. Scaling the departure by scale
    // moves the minimum to scale. Check exact translated points in
    // a short window and all nonsymmetric pairwise comparisons there.
    const Point departure = multiply(scale, step);
    std::array<std::size_t, 5> readings{};
    for (int offset = -2; offset <= 2; ++offset) {
        int j = scale + offset;
        Point visit = add(departure, multiply(-j, step));
        require(on_curve(visit), "translated point failed the curve equation");
        readings[offset + 2] = digits(visit);
        std::cout << "k=0 scale=" << scale << " j=" << j
                  << " digits=" << readings[offset + 2] << '\n';
    }
    for (int i = -2; i <= 2; ++i) {
        for (int j = i + 1; j <= 2; ++j) {
            if (i+j < 0) {
                require(readings[j+2] < readings[i+2], "descending order failed");
            } else if (i+j > 0) {
                require(readings[i+2] < readings[j+2], "ascending order failed");
            } else {
                // Here the two points are exact negatives, so they have
                // identical abscissas, even at the limited digit precision.
                require(readings[i+2] == readings[j+2], "reflection failed");
            }
        }
    }
}

int main() {
    try {
        const Point P1{-10, 7}, P2{-9, 19}, P3{-8, 23};
        require(on_curve(P1) && on_curve(P2) && on_curve(P3),
                "a starting point failed the curve equation");
        const Point S = add(multiply(-5, P1), multiply(-10, P3));
        const Point R = add(P3, multiply(-3, P2));
        // W=84S+133R=7(12S+19R).
        const Point W = multiply(7, add(multiply(12, S), multiply(19, R)));
        require(on_curve(S) && on_curve(R) && on_curve(W),
                "a constructed point failed the curve equation");
        check_triple("W", W, R, {617282, 617265, 617275});
        check_triple("-2W", multiply(-2, W), R, {2469063, 2469056, 2469076});
        check_triple("-W", negate(W), R, {617275, 617265, 617282});
        const auto centre_zero = neighbours(O, R);
        print_triple("0", centre_zero);
        require(centre_zero == Triple{14, 1, 14},
                "zero triple failed");
        check_zero_code(R, 1);
        check_zero_code(R, 8);
        std::cout << "all decimal comparison checks passed\n";
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
