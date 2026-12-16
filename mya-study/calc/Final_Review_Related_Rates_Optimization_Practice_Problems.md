# Calculus I — Final Review: Related Rates and Optimization

## Related Rates

**1.** A rectangle has its length increasing at \(2\) cm/s and its width increasing at \(3\) cm/s. Find the rate at which its area is increasing when the length is \(3\) cm and the width is \(4\) cm. Include units.

**2.** A rectangle has its length increasing at \(2\) cm/s and its width increasing at \(3\) cm/s. Find the rate at which its diagonal (the distance between opposite corners) is increasing when the length is \(3\) cm and the width is \(4\) cm. Include units.

**3.** A \(5\)-foot ladder leans against a vertical wall. The bottom of the ladder is pulled away from the wall at a constant rate of \(2\) ft/s. How fast is the top of the ladder sliding down the wall when the bottom is \(3\) ft from the wall? Include units.

**4.** A \(13\)-ft ladder leans against a wall. Its base slides away from the wall at \(2\) ft/s. How fast is the top sliding down when the base is \(5\) ft from the wall?

**5.** A \(6\)-ft person walks away from a \(15\)-ft lamp post at \(4\) ft/s. How fast is (a) the tip of the shadow moving, and (b) the length of the shadow growing?

**6.** A spherical balloon is inflated at \(100\) cm³/s. How fast is its radius increasing when \(r = 10\) cm?

Volume of a sphere: \(V = \tfrac{4}{3}\pi r^3\).

**7.** Water is pumped into an inverted conical tank (vertex down) at \(8\) ft³/min. The tank's top radius is half its height, so the water satisfies \(r = \tfrac{h}{2}\). How fast is the water level rising when the water is \(4\) ft deep?

Volume of a cone: \(V = \tfrac{1}{3}\pi r^2 h\).

**8.** A plane flies horizontally at an altitude of \(3\) mi and a speed of \(480\) mi/h, and passes directly over a radar station. How fast is the distance from the plane to the station increasing when the plane is \(4\) mi away horizontally?

**9.** An equilateral triangle has a circle inscribed in it. The area of the circle is decreasing at a rate of \(\pi\) ft²/min when the height of the triangle is \(9\) ft. How quickly is the area of the triangle decreasing at that moment? Include units.

Hint: if \(s\) is the side length and \(h\) the height of the triangle, then \(h = \tfrac{\sqrt{3}}{2}s\), and the radius of the circle is \(r = \tfrac{h}{3}\).

## Optimization

**10.** Suppose that \(xy = 36\). Find the positive numbers \(x\) and \(y\) which minimize \(x + 4y\).

**11.** Suppose that \(xy = 16\). Find the positive numbers \(x\) and \(y\) which minimize \(x + 4y\).

**12.** A farmer wants to fence in a rectangular pasture with a budget of $1000. One side of the fence is made of a fancy metal costing $15 per foot; the other three sides are made of a material costing $10 per foot. Find the maximal possible area the farmer could fence in. Include units.

**13.** Find the point(s) on the parabola \(y = x^2\) closest to the point \((0, 3)\).

**14.** A poster must have \(100\) in² of printed area, with margins of \(2\) in at the top and bottom and \(1\) in on each side. What dimensions use the least paper?

**15.** A theater sells \(400\) tickets per show at $20. For each $1 increase in price, \(10\) fewer tickets are sold. What price maximizes revenue, and what is the maximum revenue?

**16.** A closed cylindrical can must hold \(1000\) cm³. Find the radius and height that minimize the surface area.

Cylinder: \(V = \pi r^2 h\), \(S = 2\pi r^2 + 2\pi r h\).

**17.** An open-top box is made from a \(12\) cm × \(12\) cm sheet of cardboard by cutting equal squares of side \(x\) from each corner and folding up the sides. Find the largest possible volume of the box.

**18.** A wire \(100\) cm long is cut into two pieces (one piece may have length \(0\)). One piece is bent into a circle and the other into a square. How should the wire be cut to (a) minimize and (b) maximize the total area enclosed?

**19.** An orchard has \(30\) apple trees per acre, and each tree yields \(400\) apples. For each additional tree planted per acre, the yield of every tree drops by \(10\) apples. How many trees per acre maximize the total yield, and what is that yield?

## Answer Key

**1.**
**Step 1 — Relate the quantities.** \(A = \ell w\).

**Step 2 — Differentiate (product rule).**

$$\frac{dA}{dt} = \frac{d\ell}{dt}\,w + \ell\,\frac{dw}{dt}.$$

**Step 3 — Plug in** \(\ell = 3\), \(w = 4\), \(\ell' = 2\), \(w' = 3\):

$$\frac{dA}{dt} = 2(4) + 3(3) = 17 \text{ cm}^2/\text{s}.$$

**2.**
**Step 1 — Relate the quantities.** With diagonal \(D\): \(D^2 = \ell^2 + w^2\). At the instant, \(D = \sqrt{9 + 16} = 5\) cm.

**Step 2 — Differentiate.**

$$2D\,\frac{dD}{dt} = 2\ell\,\frac{d\ell}{dt} + 2w\,\frac{dw}{dt}.$$

**Step 3 — Plug in and solve.**

$$5\,\frac{dD}{dt} = 3(2) + 4(3) = 18 \quad\Longrightarrow\quad \frac{dD}{dt} = \frac{18}{5} = 3.6 \text{ cm/s}.$$

**3.**
**Step 1 — Relate the quantities.** Bottom distance \(x\), top height \(y\): \(x^2 + y^2 = 25\). When \(x = 3\), \(y = 4\).

**Step 2 — Differentiate.** \(2x\,x' + 2y\,y' = 0\).

**Step 3 — Plug in** \(x = 3\), \(y = 4\), \(x' = 2\):

$$3(2) + 4\,y' = 0 \quad\Longrightarrow\quad y' = -\frac{3}{2} \text{ ft/s}.$$

The top slides down at \(\tfrac{3}{2}\) ft/s.

**4.**
**Step 1 — Relate the quantities.** \(x^2 + y^2 = 169\). When \(x = 5\), \(y = 12\).

**Step 2 — Differentiate.** \(x\,x' + y\,y' = 0\).

**Step 3 — Plug in** \(x' = 2\):

$$5(2) + 12\,y' = 0 \quad\Longrightarrow\quad y' = -\frac{10}{12} = -\frac{5}{6} \text{ ft/s}.$$

The top slides down at \(\tfrac{5}{6}\) ft/s.

**5.**
**Step 1 — Name the variables.** Let \(x\) be the person's distance from the post and \(s\) the distance from the post to the shadow's tip.

**Step 2 — Similar triangles.** The post and the person each cast a triangle with the shadow tip:

$$\frac{15}{s} = \frac{6}{s - x} \quad\Longrightarrow\quad 15s - 15x = 6s \quad\Longrightarrow\quad s = \frac{5}{3}x.$$

**Step 3 — (a) Tip speed.** \(s' = \tfrac{5}{3}x' = \tfrac{5}{3}(4) = \tfrac{20}{3} \approx 6.67\) ft/s.

**Step 4 — (b) Shadow length.** The length is \(s - x = \tfrac{2}{3}x\), so it grows at \(\tfrac{2}{3}(4) = \tfrac{8}{3} \approx 2.67\) ft/s.

**6.**
**Step 1 — Differentiate the volume.** \(V = \tfrac{4}{3}\pi r^3 \Rightarrow \tfrac{dV}{dt} = 4\pi r^2\,\tfrac{dr}{dt}\).

**Step 2 — Plug in** \(V' = 100\), \(r = 10\):

$$100 = 4\pi(100)\,\frac{dr}{dt} \quad\Longrightarrow\quad \frac{dr}{dt} = \frac{1}{4\pi} \approx 0.080 \text{ cm/s}.$$

**7.**
**Step 1 — Eliminate \(r\).** With \(r = \tfrac{h}{2}\):

$$V = \frac{1}{3}\pi\left(\frac{h}{2}\right)^2 h = \frac{\pi h^3}{12}.$$

**Step 2 — Differentiate.** \(\dfrac{dV}{dt} = \dfrac{\pi h^2}{4}\,\dfrac{dh}{dt}\).

**Step 3 — Plug in** \(V' = 8\), \(h = 4\):

$$8 = \frac{\pi(16)}{4}\,\frac{dh}{dt} = 4\pi\,\frac{dh}{dt} \quad\Longrightarrow\quad \frac{dh}{dt} = \frac{2}{\pi} \approx 0.64 \text{ ft/min}.$$

**8.**
**Step 1 — Relate the quantities.** Horizontal distance \(x\), distance to the plane \(r\): \(r^2 = x^2 + 9\). When \(x = 4\), \(r = 5\).

**Step 2 — Differentiate.** \(r\,r' = x\,x'\).

**Step 3 — Plug in** \(x' = 480\):

$$5\,r' = 4(480) \quad\Longrightarrow\quad r' = \frac{1920}{5} = 384 \text{ mi/h}.$$

**9.**
**Step 1 — Circle's area in terms of \(h\).** With \(r = \tfrac{h}{3}\): \(C = \pi r^2 = \dfrac{\pi h^2}{9}\).

**Step 2 — Find \(dh/dt\).** Differentiate and plug in \(C' = -\pi\), \(h = 9\):

$$\frac{dC}{dt} = \frac{2\pi h}{9}\,\frac{dh}{dt} \quad\Longrightarrow\quad -\pi = 2\pi\,\frac{dh}{dt} \quad\Longrightarrow\quad \frac{dh}{dt} = -\frac{1}{2} \text{ ft/min}.$$

**Step 3 — Triangle's area in terms of \(h\).** Since \(s = \tfrac{2h}{\sqrt{3}}\):

$$A = \frac{1}{2}sh = \frac{1}{2}\cdot\frac{2h}{\sqrt{3}}\cdot h = \frac{h^2}{\sqrt{3}}.$$

**Step 4 — Differentiate and plug in.**

$$\frac{dA}{dt} = \frac{2h}{\sqrt{3}}\,\frac{dh}{dt} = \frac{18}{\sqrt{3}}\left(-\frac{1}{2}\right) = -\frac{9}{\sqrt{3}} = -3\sqrt{3} \text{ ft}^2/\text{min}.$$

The triangle's area is decreasing at \(3\sqrt{3} \approx 5.20\) ft²/min.

**10.**
**Step 1 — One variable.** \(y = \tfrac{36}{x}\), so minimize \(f(x) = x + \dfrac{144}{x}\) for \(x > 0\).

**Step 2 — Critical point.** \(f'(x) = 1 - \dfrac{144}{x^2} = 0 \Rightarrow x = 12\) (positive).

**Step 3 — Check it's a min.** \(f''(x) = \dfrac{288}{x^3} > 0\) for \(x > 0\).

**Answer:** \(x = 12\), \(y = 3\) (minimum value \(x + 4y = 24\)).

**11.**
**Step 1 — One variable.** \(y = \tfrac{16}{x}\), so minimize \(f(x) = x + \dfrac{64}{x}\) for \(x > 0\).

**Step 2 — Critical point.** \(f'(x) = 1 - \dfrac{64}{x^2} = 0 \Rightarrow x = 8\).

**Step 3 — Check it's a min.** \(f''(x) = \dfrac{128}{x^3} > 0\).

**Answer:** \(x = 8\), \(y = 2\) (minimum value \(16\)).

**12.**
**Step 1 — Variables.** Let \(\ell\) be the fancy side (and the side opposite it) and \(w\) the other two sides.

**Step 2 — Constraint (cost).** One \(\ell\) side at $15/ft, the other three sides at $10/ft:

$$15\ell + 10\ell + 10w + 10w = 1000 \quad\Longrightarrow\quad 25\ell + 20w = 1000 \quad\Longrightarrow\quad \ell = 40 - \frac{4}{5}w.$$

**Step 3 — Objective in one variable.** \(A = \ell w = 40w - \tfrac{4}{5}w^2\), \(0 < w < 50\).

**Step 4 — Critical point.** \(A'(w) = 40 - \tfrac{8}{5}w = 0 \Rightarrow w = 25\) ft, so \(\ell = 20\) ft. Since \(A'' = -\tfrac{8}{5} < 0\), this is the maximum.

**Answer:** \(A = 20 \cdot 25 = 500\) ft².

**13.**
**Step 1 — Objective.** Minimize the squared distance from \((x, x^2)\) to \((0, 3)\):

$$D = x^2 + (x^2 - 3)^2 = x^4 - 5x^2 + 9.$$

**Step 2 — Critical points.** \(D' = 4x^3 - 10x = 2x(2x^2 - 5) = 0 \Rightarrow x = 0, \pm\sqrt{5/2}\).

**Step 3 — Classify.** \(D'\) changes from \(-\) to \(+\) at \(x = \pm\sqrt{5/2}\) (minima); \(x = 0\) is a local max (\(D = 9\)).

**Answer:** \(\left(\pm\sqrt{5/2},\ \tfrac{5}{2}\right)\), at distance \(\sqrt{11/4} = \tfrac{\sqrt{11}}{2} \approx 1.66\).

**14.**
**Step 1 — Variables.** Printed width \(w\), printed height \(h = \tfrac{100}{w}\).

**Step 2 — Objective.** Paper is \((w + 2)\) wide and \((h + 4)\) tall:

$$A = (w + 2)\left(\frac{100}{w} + 4\right) = 108 + 4w + \frac{200}{w}.$$

**Step 3 — Critical point.** \(A' = 4 - \dfrac{200}{w^2} = 0 \Rightarrow w^2 = 50 \Rightarrow w = 5\sqrt{2}\), \(h = \dfrac{100}{5\sqrt{2}} = 10\sqrt{2}\). \(A'' = \tfrac{400}{w^3} > 0\), so it's a min.

**Answer:** paper \((5\sqrt{2} + 2)\) in × \((10\sqrt{2} + 4)\) in \(\approx 9.07 \times 18.14\) in.

**15.**
**Step 1 — Variables.** Let \(n\) be the number of $1 increases. Price \(20 + n\), tickets \(400 - 10n\).

**Step 2 — Objective.** \(R(n) = (20 + n)(400 - 10n) = 8000 + 200n - 10n^2\).

**Step 3 — Critical point.** \(R'(n) = 200 - 20n = 0 \Rightarrow n = 10\); \(R'' = -20 < 0\), so it's a max.

**Answer:** price $30 (300 tickets), maximum revenue $9000.

**16.**
**Step 1 — Constraint.** \(\pi r^2 h = 1000 \Rightarrow h = \dfrac{1000}{\pi r^2}\).

**Step 2 — Objective in one variable.**

$$S = 2\pi r^2 + 2\pi r\cdot\frac{1000}{\pi r^2} = 2\pi r^2 + \frac{2000}{r}.$$

**Step 3 — Critical point.** \(S' = 4\pi r - \dfrac{2000}{r^2} = 0 \Rightarrow r^3 = \dfrac{500}{\pi} \Rightarrow r = \left(\dfrac{500}{\pi}\right)^{1/3} \approx 5.42\) cm. \(S'\) changes from \(-\) to \(+\) there, so it's a min.

**Step 4 — Height.** \(h = \dfrac{1000}{\pi r^2} = \dfrac{2\pi r^3}{\pi r^2} = 2r \approx 10.84\) cm.

**17.**
**Step 1 — Objective.** The base is \((12 - 2x) \times (12 - 2x)\) and the height is \(x\):

$$V = x(12 - 2x)^2, \qquad 0 \le x \le 6.$$

**Step 2 — Critical points.** \(V' = (12 - 2x)^2 - 4x(12 - 2x) = (12 - 2x)(12 - 6x) = 0 \Rightarrow x = 2\) or \(x = 6\).

**Step 3 — Closed Interval Method.** \(V(0) = V(6) = 0\), \(V(2) = 2 \cdot 8^2 = 128\).

**Answer:** maximum volume \(128\) cm³ at \(x = 2\) cm (box \(8 \times 8 \times 2\)).

**18.**
**Step 1 — Constraint.** Circle radius \(r\), square side \(s\): \(2\pi r + 4s = 100 \Rightarrow s = 25 - \tfrac{\pi r}{2}\), with \(0 \le r \le \tfrac{50}{\pi}\).

**Step 2 — Objective.**

$$A(r) = \pi r^2 + \left(25 - \frac{\pi r}{2}\right)^2.$$

**Step 3 — Critical point.** \(A'(r) = 2\pi r - \pi\left(25 - \tfrac{\pi r}{2}\right) = 0 \Rightarrow r = \dfrac{50}{4 + \pi} \approx 7.0\) cm (then \(s = 2r \approx 14.0\) cm).

**Step 4 — Closed Interval Method.**

| \(r\) | \(A\) |
|---|---|
| \(0\) (all square) | \(625\) |
| \(\tfrac{50}{4+\pi}\) | \(\tfrac{2500}{4+\pi} \approx 350.1\) |
| \(\tfrac{50}{\pi}\) (all circle) | \(\tfrac{2500}{\pi} \approx 795.8\) |

**Answer:** (a) minimum: use \(2\pi r = \tfrac{100\pi}{4+\pi} \approx 44.0\) cm for the circle and the rest (\(\approx 56.0\) cm) for the square. (b) maximum: use all the wire for the circle.

**19.**
**Step 1 — Variables.** Let \(x\) be the number of extra trees per acre. Trees: \(30 + x\); apples per tree: \(400 - 10x\).

**Step 2 — Objective.** \(Y = (30 + x)(400 - 10x) = 12000 + 100x - 10x^2\), \(0 \le x \le 40\).

**Step 3 — Critical point.** \(Y' = 100 - 20x = 0 \Rightarrow x = 5\); \(Y'' = -20 < 0\), so it's a max.

**Answer:** \(35\) trees per acre, each yielding \(350\) apples: \(35 \times 350 = 12{,}250\) apples per acre.
