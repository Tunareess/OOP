import time

midterm_data = {

    # ─────────────────────────────────────────────
    #  THEORETICAL QUESTIONS  (T1 – T10)
    # ─────────────────────────────────────────────

    "T1": """
╔══════════════════════════════════════════════════════════════╗
║  T1. Runtime Polymorphism vs Compile-time Polymorphism       ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Explain the difference between runtime polymorphism and compile-time
polymorphism in Java. Which language features provide each of them?

──────────────────────────────────────────────────────────────
[Answer]

  COMPILE-TIME POLYMORPHISM
  ─────────────────────────
  • Also called "Static Polymorphism" or "Early Binding".
  • The compiler decides WHICH method to call before the program even runs.
  • Achieved through METHOD OVERLOADING.
  • Overloading = same method name, but different number or type of parameters
    inside the SAME class.

  Example:
    class Calculator {
        int add(int a, int b)          { return a + b; }
        double add(double a, double b) { return a + b; }
        int add(int a, int b, int c)   { return a + b + c; }
    }
    // The compiler looks at the arguments you pass and picks the right version.
    // calc.add(2, 3)       → calls version 1
    // calc.add(2.5, 3.5)   → calls version 2
    // calc.add(1, 2, 3)    → calls version 3

  RUNTIME POLYMORPHISM
  ─────────────────────
  • Also called "Dynamic Polymorphism" or "Late Binding".
  • The JVM decides WHICH method version to run WHILE the program is running.
  • Achieved through METHOD OVERRIDING + Inheritance + Polymorphic references.
  • Overriding = a child class writes a new version of a parent method
    with the EXACT same name and parameters.

  Example:
    class Animal  { void sound() { System.out.println("..."); } }
    class Dog extends Animal { void sound() { System.out.println("Woof"); } }
    class Cat extends Animal { void sound() { System.out.println("Meow"); } }

    Animal a = new Dog();   // parent reference, child object
    a.sound();              // prints "Woof"  ← decided at runtime

──────────────────────────────────────────────────────────────
[Key Difference Table]

  Feature              | Compile-time        | Runtime
  ---------------------|---------------------|----------------------
  When decided?        | At compile time     | While program runs
  Achieved by          | Method Overloading  | Method Overriding
  Same class?          | Yes                 | No (parent + child)
  Parameters same?     | No (must differ)    | Yes (must be same)
  Keyword needed?      | None                | @Override (good practice)

──────────────────────────────────────────────────────────────
[Exam Tip]
  If someone asks "which is more powerful?", the answer is RUNTIME.
  It is the backbone of OOP design because it lets you write one piece
  of code that works differently depending on the actual object type.
""",

    "T2": """
╔══════════════════════════════════════════════════════════════╗
║  T2. Method Overloading vs Method Overriding                 ║
╚══════════════════════════════════════════════════════════════╝

[Question]
What is the difference between method overloading and method overriding?

──────────────────────────────────────────────────────────────
[Answer]

  METHOD OVERLOADING
  ───────────────────
  • Happens INSIDE THE SAME CLASS.
  • You write multiple methods with the same name but different parameters.
  • The compiler uses the argument list to decide which one to call.
  • Return type alone is NOT enough to overload (will cause a compile error).

  Example:
    class Printer {
        void print(String text)        { System.out.println(text); }
        void print(int number)         { System.out.println(number); }
        void print(String text, int n) { System.out.println(text + " " + n); }
    }

  Rules for Overloading:
    ✓ Different number of parameters
    ✓ Different types of parameters
    ✓ Different order of parameter types
    ✗ Only different return type = NOT valid overloading

  METHOD OVERRIDING
  ──────────────────
  • Happens between a PARENT CLASS and a CHILD CLASS.
  • The child class rewrites a method from the parent.
  • The method signature (name + parameters) must be EXACTLY the same.
  • The @Override annotation is recommended — it asks the compiler to verify.
  • The return type must be the same (or a subtype — called covariant return).
  • You CANNOT override private or static methods.

  Example:
    class Vehicle {
        void startEngine() { System.out.println("Generic engine starts."); }
    }
    class Car extends Vehicle {
        @Override
        void startEngine() { System.out.println("Car engine roars!"); }
    }

──────────────────────────────────────────────────────────────
[Key Difference Table]

  Feature          | Overloading              | Overriding
  -----------------|--------------------------|----------------------------
  Where?           | Same class               | Parent + child classes
  Parameters       | Must be different        | Must be identical
  Return type      | Can differ               | Must be same (or subtype)
  Resolved when?   | Compile time             | Runtime
  @Override needed?| No                       | Recommended, yes
  static methods?  | Yes, can overload        | No, cannot override

──────────────────────────────────────────────────────────────
[Exam Tip]
  The word "LOAD" in overLOADing → you are loading multiple versions
  into the same class.
  The word "RIDE" in overRIDing → the child is riding over (replacing)
  the parent's version.
""",

    "T3": """
╔══════════════════════════════════════════════════════════════╗
║  T3. The super and this Keywords                             ║
╚══════════════════════════════════════════════════════════════╝

[Question]
What is the purpose of the super and this keyword in Java?

──────────────────────────────────────────────────────────────
[Answer]

  THE "this" KEYWORD
  ───────────────────
  • "this" is a reference to THE CURRENT OBJECT — the object that is
    currently being worked on.
  • Used to remove ambiguity when a parameter name is the same as a field name.
  • Can also call another constructor in the same class: this(...)

  Example — resolving ambiguity:
    class Student {
        String name;
        int age;

        Student(String name, int age) {
            this.name = name;   // "this.name" = the field of the object
            this.age = age;     // "age" alone = the parameter (local)
        }
    }
    // Without "this", Java would assign the parameter to itself (no-op).

  Example — calling another constructor:
    class Box {
        int width, height;
        Box()            { this(10, 10); }     // calls the constructor below
        Box(int w, int h){ this.width = w; this.height = h; }
    }

  THE "super" KEYWORD
  ────────────────────
  • "super" is a reference to THE PARENT CLASS of the current object.
  • Used in 2 ways:
      1. super(...)   → calls the parent's constructor (must be FIRST LINE)
      2. super.method() → calls the parent's version of an overridden method

  Example — calling parent constructor:
    class Person {
        String name;
        Person(String name) { this.name = name; }
    }
    class Student extends Person {
        String university;
        Student(String name, String university) {
            super(name);                  // initializes Person's fields
            this.university = university;
        }
    }

  Example — calling parent method:
    class Animal {
        void describe() { System.out.println("I am an animal."); }
    }
    class Dog extends Animal {
        @Override
        void describe() {
            super.describe();             // prints "I am an animal."
            System.out.println("I am also a dog.");
        }
    }

──────────────────────────────────────────────────────────────
[Key Difference Table]

  Keyword  | Refers to        | Common uses
  ---------|------------------|--------------------------------------
  this     | Current object   | this.field, this(), constructor chain
  super    | Parent class     | super(), super.method()

──────────────────────────────────────────────────────────────
[Exam Tip]
  super() MUST be the very first statement inside a constructor.
  If you don't write it manually, Java inserts super() automatically
  (calls the parent's no-argument constructor).
""",

    "T4": """
╔══════════════════════════════════════════════════════════════╗
║  T4. Why Can't We Instantiate an Abstract Class?             ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Why can't we create an object from an abstract class, and what is the
real purpose of abstract classes in design?

──────────────────────────────────────────────────────────────
[Answer]

  WHY CAN'T WE CREATE AN OBJECT?
  ────────────────────────────────
  An abstract class is INCOMPLETE BY DESIGN.
  It can contain abstract methods — methods that have a name and parameters
  but NO BODY (no implementation).

  If Java allowed you to create an object of an abstract class,
  you could call a method that has no code → program would crash.
  So Java prevents this at compile time.

  Example:
    abstract class Shape {
        abstract double calculateArea();   // no body — incomplete!
    }

    Shape s = new Shape();   // ✗ COMPILE ERROR: Shape is abstract
    // You can't call s.calculateArea() — there's nothing to run!

  THE REAL PURPOSE — A DESIGN TEMPLATE
  ──────────────────────────────────────
  Abstract classes act as a BLUEPRINT or CONTRACT for child classes.
  They say: "Every class that extends me MUST implement these methods."

  This is powerful because:
    • It enforces consistency — all children have the same methods.
    • It allows shared code — non-abstract methods can be inherited.
    • It enables polymorphism — you can use a Shape reference for any shape.

  Example showing the purpose:
    abstract class Shape {
        String color;                          // shared field for all shapes
        Shape(String color) { this.color = color; }

        abstract double calculateArea();       // MUST be implemented by child
        abstract double calculatePerimeter();  // MUST be implemented by child

        void displayColor() {                  // shared method — no need to repeat
            System.out.println("Color: " + color);
        }
    }

    class Circle extends Shape {
        double radius;
        Circle(String color, double radius) {
            super(color);
            this.radius = radius;
        }
        @Override double calculateArea()      { return Math.PI * radius * radius; }
        @Override double calculatePerimeter() { return 2 * Math.PI * radius; }
    }

    class Rectangle extends Shape {
        double w, h;
        Rectangle(String color, double w, double h) {
            super(color);
            this.w = w; this.h = h;
        }
        @Override double calculateArea()      { return w * h; }
        @Override double calculatePerimeter() { return 2 * (w + h); }
    }

    // Polymorphic usage:
    Shape s1 = new Circle("Red", 5);
    Shape s2 = new Rectangle("Blue", 4, 6);
    s1.calculateArea();   // calls Circle's version
    s2.calculateArea();   // calls Rectangle's version

──────────────────────────────────────────────────────────────
[Exam Tip]
  Abstract class = "I know WHAT needs to be done, but not HOW."
  Child class     = "I know HOW to do it."
""",

    "T5": """
╔══════════════════════════════════════════════════════════════╗
║  T5. Interface vs Abstract Class                             ║
╚══════════════════════════════════════════════════════════════╝

[Question]
What are the main differences between an interface and an abstract class
in Java? In which scenarios is each one more suitable?

──────────────────────────────────────────────────────────────
[Answer]

  INTERFACE
  ──────────
  • A pure contract — defines WHAT methods a class must have.
  • Before Java 8: could only contain abstract methods and constants.
  • Java 8+: can have default and static methods.
  • A class can IMPLEMENT as many interfaces as it wants (multiple inheritance).
  • Cannot have constructors.
  • All methods are implicitly public and abstract (unless default/static).
  • Fields are implicitly public static final (constants).

  Example:
    interface Printable {
        void print();                        // implicitly abstract
    }
    interface Scannable {
        void scan();
    }
    class MultifunctionPrinter implements Printable, Scannable {
        public void print() { System.out.println("Printing..."); }
        public void scan()  { System.out.println("Scanning..."); }
    }

  ABSTRACT CLASS
  ───────────────
  • A partial implementation — can mix abstract AND non-abstract methods.
  • Can have constructors, instance fields, and full method bodies.
  • A class can only EXTEND ONE abstract class (single inheritance in Java).
  • Methods can be any access modifier (private, protected, public).

  Example:
    abstract class Animal {
        String name;
        Animal(String name) { this.name = name; }
        abstract void sound();
        void breathe() { System.out.println(name + " is breathing."); }
    }
    class Dog extends Animal {
        Dog(String name) { super(name); }
        @Override void sound() { System.out.println("Woof!"); }
    }

──────────────────────────────────────────────────────────────
[Comparison Table]

  Feature                | Interface              | Abstract Class
  -----------------------|------------------------|---------------------------
  Method bodies          | Only default/static    | Yes, allowed
  Fields                 | Constants only         | Any type of field
  Constructor            | No                     | Yes
  Multiple inheritance   | Yes (implements many)  | No (extends only one)
  Access modifiers       | public only            | Any modifier
  When introduced?       | Java 1.1               | Java 1.0

──────────────────────────────────────────────────────────────
[When to use which?]

  Use INTERFACE when:
    • Unrelated classes need the same capability.
      (e.g., a Bird and an Airplane both can Flyable)
    • You need multiple inheritance of type.
    • You are defining a role/capability, not a family.

  Use ABSTRACT CLASS when:
    • Classes are closely related and share common code.
    • You want to provide a partial base implementation.
    • You need constructors or non-constant fields.
      (e.g., Animal → Dog, Cat, Bird — they share breathe(), name, etc.)

──────────────────────────────────────────────────────────────
[Exam Tip]
  Interface  → "CAN DO" relationship  (Printable, Flyable, Saveable)
  Abstract   → "IS A"  relationship   (Animal, Shape, Vehicle)
""",

    "T6": """
╔══════════════════════════════════════════════════════════════╗
║  T6. Why Do We Use Access Modifiers?                         ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Why do we use access modifiers (private, protected, public) in OOP design?

──────────────────────────────────────────────────────────────
[Answer]

  Access modifiers are the gatekeepers of your class.
  They control WHICH code outside the class is allowed to see or touch
  your fields and methods.

  THE FOUR ACCESS MODIFIERS IN JAVA
  ───────────────────────────────────

  1. private
     • Accessible ONLY inside the same class.
     • Nothing outside — not even a child class — can see it directly.
     • This is the tightest protection.

  2. (default / package-private)
     • No keyword written. Accessible within the same PACKAGE only.

  3. protected
     • Accessible inside the same class AND all child classes,
       even if they are in different packages.

  4. public
     • Accessible from ANYWHERE.
     • No restrictions at all.

  Visibility Summary:
    Modifier    | Same class | Same package | Subclass | Everywhere
    ------------|------------|--------------|----------|-----------
    private     |     ✓      |      ✗       |    ✗     |     ✗
    (default)   |     ✓      |      ✓       |    ✗     |     ✗
    protected   |     ✓      |      ✓       |    ✓     |     ✗
    public      |     ✓      |      ✓       |    ✓     |     ✓

  WHY IT MATTERS — ENCAPSULATION
  ────────────────────────────────
  Without access control, any code anywhere could change any field
  to an invalid value and break your object's integrity.

  Bad design (no protection):
    class BankAccount {
        double balance = 1000;  // anyone can write: account.balance = -99999;
    }

  Good design (with protection):
    class BankAccount {
        private double balance = 1000;

        public void deposit(double amount) {
            if (amount > 0) balance += amount;      // validated!
        }
        public void withdraw(double amount) {
            if (amount > 0 && amount <= balance) balance -= amount;
        }
        public double getBalance() { return balance; }
    }

  Now balance can only change through validated methods.
  The object ALWAYS stays in a valid state.

──────────────────────────────────────────────────────────────
[Exam Tip]
  A common pattern: fields are private, getters/setters are public.
  This is the foundation of encapsulation — keep data private,
  expose controlled access through methods.
""",

    "T7": """
╔══════════════════════════════════════════════════════════════╗
║  T7. Parent Reference Pointing to Child Object               ║
╚══════════════════════════════════════════════════════════════╝

[Question]
If a parent class reference points to a child class object, which methods
and variables are accessible at compile time and which method
implementation is chosen at runtime?

──────────────────────────────────────────────────────────────
[Answer]

  Setup Example:
    class Animal {
        String type = "Animal";
        void sound() { System.out.println("Generic sound"); }
        void breathe() { System.out.println("Breathing..."); }
    }
    class Dog extends Animal {
        String type = "Dog";          // hides the parent field
        @Override
        void sound() { System.out.println("Woof!"); }
        void fetch() { System.out.println("Fetching ball!"); }  // Dog-only
    }

    Animal ref = new Dog();   // Parent reference → Child object

  AT COMPILE TIME (what the compiler allows you to call)
  ────────────────────────────────────────────────────────
  The compiler looks at the REFERENCE TYPE (Animal).
  It only allows you to call methods that exist in Animal.

    ref.sound();      // ✓ allowed — Animal has sound()
    ref.breathe();    // ✓ allowed — Animal has breathe()
    ref.fetch();      // ✗ COMPILE ERROR — Animal doesn't have fetch()
                      //   even though the actual object (Dog) does!

  To call fetch(), you must CAST:
    ((Dog) ref).fetch();    // ✓ works — but can throw ClassCastException

  AT RUNTIME (which actual code runs)
  ─────────────────────────────────────
  The JVM looks at the ACTUAL OBJECT TYPE (Dog).
  If Dog has overridden the method, Dog's version runs.

    ref.sound();      // prints "Woof!" ← Dog's version runs, NOT Animal's
    ref.breathe();    // prints "Breathing..." ← not overridden, Animal's runs

  FIELDS ARE DIFFERENT — NO RUNTIME POLYMORPHISM
  ────────────────────────────────────────────────
  Fields are NOT overridden — they are HIDDEN.
  The field you get depends on the reference type, not the object type.

    System.out.println(ref.type);           // prints "Animal" ← reference type wins
    System.out.println(((Dog)ref).type);    // prints "Dog"

──────────────────────────────────────────────────────────────
[Summary Table]

  What?        | Decided by           | Rule
  -------------|----------------------|--------------------------------
  What you can | Reference type       | Only parent's methods visible
  call         | (compile time check) | at compile time
  -------------|----------------------|--------------------------------
  Which method | Object type          | Child's override runs if exists
  actually runs| (runtime check)      | (dynamic dispatch)
  -------------|----------------------|--------------------------------
  Field value  | Reference type       | No polymorphism for fields

──────────────────────────────────────────────────────────────
[Exam Tip]
  Methods → polymorphic (runtime decides)
  Fields  → NOT polymorphic (compile-time reference wins)
""",

    "T8": """
╔══════════════════════════════════════════════════════════════╗
║  T8. Encapsulation Is More Than Private Fields               ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Why is encapsulation not just "making fields private"? Explain its role
in protecting object validity.

──────────────────────────────────────────────────────────────
[Answer]

  COMMON MISCONCEPTION
  ─────────────────────
  Many beginners think: "I made my fields private → I've done encapsulation."
  That is only STEP ONE. Making a field private without validation is
  almost pointless.

  Example of BAD encapsulation (private but unprotected):
    class Person {
        private int age;

        public void setAge(int age) {
            this.age = age;   // No check! Someone can write setAge(-50)
        }
        public int getAge() { return age; }
    }
    // p.setAge(-50); → age is now -50. Object is in an INVALID STATE.

  REAL ENCAPSULATION = HIDING + VALIDATING
  ─────────────────────────────────────────
  True encapsulation means:
    1. Hide the data (private fields) — so external code can't bypass logic.
    2. Control access through methods — so you can VALIDATE before changing.
    3. Keep the object always in a VALID, CONSISTENT STATE.

  Example of GOOD encapsulation:
    class Person {
        private int age;
        private String name;

        public void setAge(int age) {
            if (age >= 0 && age <= 150) {
                this.age = age;
            } else {
                System.out.println("Invalid age. Not updated.");
            }
        }

        public void setName(String name) {
            if (name != null && !name.isEmpty()) {
                this.name = name;
            }
        }

        public int getAge()    { return age; }
        public String getName(){ return name; }
    }

  WHY THIS MATTERS IN DESIGN
  ───────────────────────────
  • Prevents bugs — invalid states never exist inside the object.
  • Reduces coupling — other classes don't depend on internal structure.
  • Easier to change later — you can change internal storage without
    breaking code that uses the class (as long as the public API stays same).
  • Self-documenting — the setter describes what valid data looks like.

  Real-world analogy:
    A vending machine's cash drawer is private (you can't open it directly).
    You interact through the insert-coin slot (setter) and the take-change
    button (getter). The machine validates your money before accepting it.
    That's encapsulation.

──────────────────────────────────────────────────────────────
[Exam Tip]
  The examiner wants to hear: "Encapsulation protects object validity
  through controlled access and validation in setter methods,
  not just by making fields private."
""",

    "T9": """
╔══════════════════════════════════════════════════════════════╗
║  T9. Can a Constructor Be Overridden?                        ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Can a constructor be overridden? Why or why not? How is constructor
behavior reused in inheritance?

──────────────────────────────────────────────────────────────
[Answer]

  SHORT ANSWER: NO. Constructors CANNOT be overridden.

  WHY NOT?
  ─────────
  Overriding requires:
    1. The method to be INHERITED by the child class.
    2. The child to redefine it with the SAME signature.

  Constructors are NOT inherited. Each class owns its own constructors.
  A constructor always has the SAME NAME as its class.

  Therefore:
    • Person's constructor is named Person(...)
    • Student's constructor is named Student(...)
    They are completely different constructors with different names.
    "Overriding" them makes no sense.

  Example:
    class Person {
        Person(String name) { System.out.println("Person created: " + name); }
    }
    class Student extends Person {
        // This is a NEW constructor, not an override of Person's:
        Student(String name, String uni) {
            super(name);   // reuses Person's constructor logic
            System.out.println("Student at: " + uni);
        }
    }

  HOW CONSTRUCTOR BEHAVIOR IS REUSED — super()
  ──────────────────────────────────────────────
  Even though constructors aren't overridden, their LOGIC can be reused
  using super().

  Rules of super():
    • Must be the FIRST line inside the child's constructor.
    • If you don't write super() yourself, Java inserts super() (no-args)
      automatically — this can cause a compile error if the parent
      has no no-argument constructor.

  Multi-level example:
    class A {
        A() { System.out.println("A created"); }
    }
    class B extends A {
        B() { super(); System.out.println("B created"); }
    }
    class C extends B {
        C() { super(); System.out.println("C created"); }
    }

    new C();
    // Output:
    //   A created
    //   B created
    //   C created
    // The chain always starts from the TOP of the hierarchy.

  CONSTRUCTOR OVERLOADING (not overriding)
  ─────────────────────────────────────────
  A class CAN have multiple constructors — but that is OVERLOADING,
  not overriding.
    class Box {
        Box()              { ... }   // overloaded — different params
        Box(int size)      { ... }
        Box(int w, int h)  { ... }
    }

──────────────────────────────────────────────────────────────
[Exam Tip]
  "Constructors are not inherited, therefore they cannot be overridden.
  Their behavior is reused through super() calls in the child constructor."
""",

    "T10": """
╔══════════════════════════════════════════════════════════════╗
║  T10. What Problem Does Polymorphism Solve?                  ║
╚══════════════════════════════════════════════════════════════╝

[Question]
What problem does polymorphism solve in real software design?
Why is it better than writing separate logic for each class type?

──────────────────────────────────────────────────────────────
[Answer]

  THE PROBLEM WITHOUT POLYMORPHISM
  ──────────────────────────────────
  Imagine a payment processing system with 3 payment types.
  Without polymorphism, you write this:

    void processPayment(Object payment) {
        if (payment instanceof CreditCard) {
            ((CreditCard) payment).payByCreditCard();
        } else if (payment instanceof PayPal) {
            ((PayPal) payment).payByPayPal();
        } else if (payment instanceof Bitcoin) {
            ((Bitcoin) payment).payByBitcoin();
        }
        // Add ApplePay? You must EDIT this existing code again.
    }

  Problems:
    ✗ You must edit existing, tested code every time a new type is added.
    ✗ Code grows endlessly as you add types.
    ✗ Easy to forget a branch or introduce bugs.
    ✗ Violates the Open/Closed Principle.

  THE SOLUTION WITH POLYMORPHISM
  ────────────────────────────────
  Define a common interface or parent class. Each type implements its own
  version of the method. The calling code stays the same forever.

    interface Payment {
        void pay(double amount);
    }
    class CreditCard implements Payment {
        public void pay(double a) { System.out.println("Credit card: $" + a); }
    }
    class PayPal implements Payment {
        public void pay(double a) { System.out.println("PayPal: $" + a); }
    }
    class Bitcoin implements Payment {
        public void pay(double a) { System.out.println("Bitcoin: " + a + " BTC"); }
    }

    // THIS METHOD NEVER CHANGES, even when you add new payment types:
    void processPayment(Payment payment, double amount) {
        payment.pay(amount);    // polymorphic call
    }

    // Adding ApplePay:
    class ApplePay implements Payment {
        public void pay(double a) { System.out.println("Apple Pay: $" + a); }
    }
    // processPayment() above doesn't need any changes. ← This is the power!

  OPEN/CLOSED PRINCIPLE
  ──────────────────────
  Polymorphism enables this core design principle:
    • OPEN for extension  → add new types freely (new class)
    • CLOSED for modification → don't touch existing, working code

  REAL-WORLD ANALOGY
  ───────────────────
  A power outlet is polymorphic.
  It provides a standard interface (the socket).
  You can plug in a phone charger, a lamp, or a laptop.
  The wall doesn't need to know which device it is.
  You just "plug it in" (polymorphism) and it works.

──────────────────────────────────────────────────────────────
[Exam Tip]
  Polymorphism solves the problem of type-specific branching logic.
  It allows one piece of code to handle many types cleanly,
  and makes the system easy to extend without breaking existing code.
""",

    # ─────────────────────────────────────────────
    #  PRACTICAL QUESTIONS  (P1 – P20)
    # ─────────────────────────────────────────────

    "P1": """
╔══════════════════════════════════════════════════════════════╗
║  P1. Person and Student                                      ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Create a class Person with fields name and age, and method printInfo().
Create a class Student that extends Person and adds field university.
Override printInfo() so that it prints all information.
Use super where appropriate.

──────────────────────────────────────────────────────────────
[Answer — Java Code]

  // ── Parent Class ──────────────────────────────────────────
  class Person {
      String name;
      int age;

      Person(String name, int age) {
          this.name = name;
          this.age  = age;
      }

      void printInfo() {
          System.out.println("Name: " + name);
          System.out.println("Age : " + age);
      }
  }

  // ── Child Class ────────────────────────────────────────────
  class Student extends Person {
      String university;

      Student(String name, int age, String university) {
          super(name, age);              // reuse Person's constructor
          this.university = university;
      }

      @Override
      void printInfo() {
          super.printInfo();             // prints name and age
          System.out.println("University: " + university);
      }
  }

  // ── Test (main method) ─────────────────────────────────────
  public class Main {
      public static void main(String[] args) {
          Student s1 = new Student("Alice", 20, "MIT");
          s1.printInfo();
      }
  }

  /* Expected Output:
       Name: Alice
       Age : 20
       University: MIT
  */

──────────────────────────────────────────────────────────────
[Step-by-step Explanation]

  Step 1: Person class
    • Two fields: name (String) and age (int).
    • Constructor uses "this.name = name" to distinguish the field
      from the parameter (both have the same name).
    • printInfo() simply prints both fields.

  Step 2: Student class
    • "extends Person" means Student IS a Person and inherits everything.
    • Constructor takes 3 arguments. The first two are for Person,
      so we pass them up with super(name, age).
    • @Override tells Java: "I'm replacing the parent's printInfo()."
    • super.printInfo() inside the override prints name and age first,
      then we add the university line. No code duplication!

  Step 3: Object creation
    • Student s1 = new Student("Alice", 20, "MIT")
      triggers: Student constructor → super(name, age) → Person constructor

──────────────────────────────────────────────────────────────
[Key Concepts Tested]
  ✓ Inheritance (extends)
  ✓ Constructor chaining with super()
  ✓ Method overriding with @Override
  ✓ Calling parent method with super.printInfo()
  ✓ this keyword to resolve ambiguity
""",

    "P2": """
╔══════════════════════════════════════════════════════════════╗
║  P2. Employee and Manager                                    ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Create a class Employee with fields name and salary, and method
calculateBonus() that returns 10% of salary.
Create a class Manager that extends Employee and overrides
calculateBonus() to return 20% of salary.

──────────────────────────────────────────────────────────────
[Answer — Java Code]

  class Employee {
      String name;
      double salary;

      Employee(String name, double salary) {
          this.name   = name;
          this.salary = salary;
      }

      double calculateBonus() {
          return salary * 0.10;    // 10% for regular employees
      }

      void displayInfo() {
          System.out.println(name + " | Salary: $" + salary
                             + " | Bonus: $" + calculateBonus());
      }
  }

  class Manager extends Employee {

      Manager(String name, double salary) {
          super(name, salary);     // reuse Employee's constructor
      }

      @Override
      double calculateBonus() {
          return salary * 0.20;    // 20% for managers
      }
  }

  public class Main {
      public static void main(String[] args) {
          Employee e1 = new Employee("Bob",   50000);
          Manager  m1 = new Manager("Alice", 80000);

          e1.displayInfo();
          m1.displayInfo();

          // Polymorphic usage:
          Employee ref = new Manager("Carol", 90000);
          System.out.println("Carol's bonus: $" + ref.calculateBonus());
      }
  }

  /* Expected Output:
       Bob   | Salary: $50000.0 | Bonus: $5000.0
       Alice | Salary: $80000.0 | Bonus: $16000.0
       Carol's bonus: $18000.0      ← Manager's version called at runtime
  */

──────────────────────────────────────────────────────────────
[Key Concepts Tested]
  ✓ Method overriding (calculateBonus)
  ✓ Runtime polymorphism — Employee ref calls Manager's bonus
  ✓ super() constructor call
  ✓ Inherited methods (displayInfo is used by Manager without rewriting it)
""",

    "P3": """
╔══════════════════════════════════════════════════════════════╗
║  P3. Animal and Bird                                         ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Create a class Animal with method move().
Create a class Bird that extends Animal and overrides move() to print
a more specific message.
Create objects of both classes and call move().

──────────────────────────────────────────────────────────────
[Answer — Java Code]

  class Animal {
      String name;

      Animal(String name) {
          this.name = name;
      }

      void move() {
          System.out.println(name + " moves from one place to another.");
      }
  }

  class Bird extends Animal {

      Bird(String name) {
          super(name);
      }

      @Override
      void move() {
          System.out.println(name + " spreads its wings and flies through the sky.");
      }
  }

  public class Main {
      public static void main(String[] args) {
          Animal a1 = new Animal("Generic Animal");
          Bird   b1 = new Bird("Eagle");

          a1.move();     // calls Animal's version
          b1.move();     // calls Bird's version

          // Demonstrates runtime polymorphism:
          Animal ref = new Bird("Sparrow");
          ref.move();    // calls Bird's version even though ref is Animal type
      }
  }

  /* Expected Output:
       Generic Animal moves from one place to another.
       Eagle spreads its wings and flies through the sky.
       Sparrow spreads its wings and flies through the sky.
  */

──────────────────────────────────────────────────────────────
[Key Concepts Tested]
  ✓ Basic inheritance
  ✓ Method overriding
  ✓ Runtime polymorphism with parent reference
""",

    "P4": """
╔══════════════════════════════════════════════════════════════╗
║  P4. Shape and Rectangle (Abstract Class)                    ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Create an abstract class Shape with abstract method calculateArea().
Create a class Rectangle that extends Shape and has fields width and height.
Implement calculateArea().

──────────────────────────────────────────────────────────────
[Answer — Java Code]

  // ── Abstract Parent ────────────────────────────────────────
  abstract class Shape {
      String color;

      Shape(String color) {
          this.color = color;
      }

      // Abstract method — no body, MUST be implemented by child
      abstract double calculateArea();

      // Concrete method — inherited as-is by all children
      void displayInfo() {
          System.out.println("Color: " + color
                             + " | Area: " + calculateArea());
      }
  }

  // ── Concrete Child ─────────────────────────────────────────
  class Rectangle extends Shape {
      double width;
      double height;

      Rectangle(String color, double width, double height) {
          super(color);           // passes color up to Shape
          this.width  = width;
          this.height = height;
      }

      @Override
      double calculateArea() {
          return width * height;
      }
  }

  // ── Another Concrete Child (bonus example) ─────────────────
  class Circle extends Shape {
      double radius;

      Circle(String color, double radius) {
          super(color);
          this.radius = radius;
      }

      @Override
      double calculateArea() {
          return Math.PI * radius * radius;
      }
  }

  public class Main {
      public static void main(String[] args) {
          Rectangle r = new Rectangle("Blue", 5, 3);
          Circle    c = new Circle("Red", 4);

          r.displayInfo();
          c.displayInfo();

          // Shape s = new Shape("Green");  ← COMPILE ERROR! Cannot instantiate
      }
  }

  /* Expected Output:
       Color: Blue | Area: 15.0
       Color: Red  | Area: 50.26...
  */

──────────────────────────────────────────────────────────────
[Key Concepts Tested]
  ✓ Abstract class and abstract method syntax
  ✓ Cannot instantiate abstract class
  ✓ Concrete child must implement all abstract methods
  ✓ Polymorphism through Shape reference
""",

    "P5": """
╔══════════════════════════════════════════════════════════════╗
║  P5. Vehicle and Car                                         ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Create a class Vehicle with field brand and method startEngine().
Create a class Car that extends Vehicle and overrides startEngine().
Also add a constructor to Car that uses super(...) to initialize
the parent field.

──────────────────────────────────────────────────────────────
[Answer — Java Code]

  class Vehicle {
      String brand;

      Vehicle(String brand) {
          this.brand = brand;
      }

      void startEngine() {
          System.out.println(brand + ": engine started.");
      }

      void stopEngine() {
          System.out.println(brand + ": engine stopped.");
      }
  }

  class Car extends Vehicle {
      int year;

      Car(String brand, int year) {
          super(brand);    // initializes Vehicle's 'brand' field
          this.year = year;
      }

      @Override
      void startEngine() {
          System.out.println(brand + " (" + year + "): car engine roars to life!");
      }
  }

  public class Main {
      public static void main(String[] args) {
          Vehicle v = new Vehicle("GenericVehicle");
          Car     c = new Car("Toyota", 2023);

          v.startEngine();
          c.startEngine();
          c.stopEngine();    // inherited from Vehicle, not overridden

          // Polymorphism:
          Vehicle ref = new Car("BMW", 2024);
          ref.startEngine();    // Car's version runs
      }
  }

  /* Expected Output:
       GenericVehicle: engine started.
       Toyota (2023): car engine roars to life!
       Toyota: engine stopped.
       BMW (2024): car engine roars to life!
  */

──────────────────────────────────────────────────────────────
[Key Concepts Tested]
  ✓ super(...) to pass fields to parent constructor
  ✓ Inherited method (stopEngine) used without override
  ✓ Overriding startEngine() with more specific output
  ✓ Runtime polymorphism
""",

    "P6": """
╔══════════════════════════════════════════════════════════════╗
║  P6. Account and SavingsAccount                              ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Create a class Account with field balance and method withdraw(double amount).
Create a class SavingsAccount that extends Account and overrides withdraw()
so that withdrawal is allowed only if at least 100 remains in the account.

──────────────────────────────────────────────────────────────
[Answer — Java Code]

  class Account {
      double balance;

      Account(double balance) {
          this.balance = balance;
      }

      void withdraw(double amount) {
          if (amount <= 0) {
              System.out.println("Invalid amount.");
              return;
          }
          balance -= amount;
          System.out.println("Withdrew: $" + amount
                             + " | New balance: $" + balance);
      }

      void showBalance() {
          System.out.println("Balance: $" + balance);
      }
  }

  class SavingsAccount extends Account {

      SavingsAccount(double balance) {
          super(balance);
      }

      @Override
      void withdraw(double amount) {
          if (balance - amount < 100) {
              System.out.println("Withdrawal denied. Minimum balance of "
                                 + "$100 must be maintained.");
              System.out.println("Current balance: $" + balance);
          } else {
              super.withdraw(amount);   // reuse parent's withdrawal logic
          }
      }
  }

  public class Main {
      public static void main(String[] args) {
          SavingsAccount sa = new SavingsAccount(500);

          sa.withdraw(350);    // 500 - 350 = 150 ≥ 100 → allowed
          sa.withdraw(100);    // 150 - 100 = 50  < 100 → denied
          sa.withdraw(40);     // 150 - 40  = 110 ≥ 100 → allowed
          sa.showBalance();
      }
  }

  /* Expected Output:
       Withdrew: $350.0 | New balance: $150.0
       Withdrawal denied. Minimum balance of $100 must be maintained.
       Current balance: $150.0
       Withdrew: $40.0 | New balance: $110.0
       Balance: $110.0
  */

──────────────────────────────────────────────────────────────
[Key Concepts Tested]
  ✓ Overriding to ADD validation logic
  ✓ Calling super.withdraw() to reuse parent logic without duplicating it
  ✓ Encapsulation protecting balance integrity
""",

    "P7": """
╔══════════════════════════════════════════════════════════════╗
║  P7. Product and DiscountedProduct                           ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Create a class Product with fields name and price, and method getFinalPrice().
Create a class DiscountedProduct that extends Product, adds field
discountPercent, and overrides getFinalPrice().

──────────────────────────────────────────────────────────────
[Answer — Java Code]

  class Product {
      String name;
      double price;

      Product(String name, double price) {
          this.name  = name;
          this.price = price;
      }

      double getFinalPrice() {
          return price;    // no discount — full price
      }

      void displayProduct() {
          System.out.println("Product: " + name
                             + " | Final Price: $" + getFinalPrice());
      }
  }

  class DiscountedProduct extends Product {
      double discountPercent;

      DiscountedProduct(String name, double price, double discountPercent) {
          super(name, price);
          this.discountPercent = discountPercent;
      }

      @Override
      double getFinalPrice() {
          double discountAmount = price * (discountPercent / 100);
          return price - discountAmount;
      }

      void displayDiscount() {
          System.out.println("Product: " + name
                             + " | Original: $" + price
                             + " | Discount: " + discountPercent + "%"
                             + " | Final: $" + getFinalPrice());
      }
  }

  public class Main {
      public static void main(String[] args) {
          Product p1           = new Product("Pen", 2.00);
          DiscountedProduct p2 = new DiscountedProduct("Laptop", 1000, 15);
          DiscountedProduct p3 = new DiscountedProduct("Phone",  800,  10);

          p1.displayProduct();
          p2.displayDiscount();
          p3.displayDiscount();

          // Polymorphism: parent reference calls child's getFinalPrice()
          Product ref = new DiscountedProduct("Headphones", 200, 25);
          System.out.println("Final: $" + ref.getFinalPrice()); // 150.0
      }
  }

  /* Expected Output:
       Product: Pen        | Final Price: $2.0
       Product: Laptop | Original: $1000.0 | Discount: 15.0% | Final: $850.0
       Product: Phone  | Original: $800.0  | Discount: 10.0% | Final: $720.0
       Final: $150.0
  */

──────────────────────────────────────────────────────────────
[Key Concepts Tested]
  ✓ Adding an extra field in the child class
  ✓ Overriding getFinalPrice() with calculated logic
  ✓ Runtime polymorphism — Product ref calls Discounted version
""",

    "P8": """
╔══════════════════════════════════════════════════════════════╗
║  P8. Device and Laptop                                       ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Create a class Device with fields brand and model, and method turnOn().
Create a class Laptop that extends Device, adds field ram, and
overrides turnOn() with a more specific message.

──────────────────────────────────────────────────────────────
[Answer — Java Code]

  class Device {
      String brand;
      String model;

      Device(String brand, String model) {
          this.brand = brand;
          this.model = model;
      }

      void turnOn() {
          System.out.println(brand + " " + model + " is powering on...");
      }

      void turnOff() {
          System.out.println(brand + " " + model + " is shutting down.");
      }
  }

  class Laptop extends Device {
      int ram;       // RAM size in GB

      Laptop(String brand, String model, int ram) {
          super(brand, model);
          this.ram = ram;
      }

      @Override
      void turnOn() {
          System.out.println(brand + " " + model + " laptop with " + ram
                             + "GB RAM is booting up. Loading OS...");
      }
  }

  public class Main {
      public static void main(String[] args) {
          Device d  = new Device("Samsung", "TV-55");
          Laptop l1 = new Laptop("Dell", "XPS 15", 32);
          Laptop l2 = new Laptop("Apple", "MacBook Pro", 16);

          d.turnOn();
          l1.turnOn();
          l1.turnOff();    // inherited, not overridden
          l2.turnOn();
      }
  }

  /* Expected Output:
       Samsung TV-55 is powering on...
       Dell XPS 15 laptop with 32GB RAM is booting up. Loading OS...
       Dell XPS 15 is shutting down.
       Apple MacBook Pro laptop with 16GB RAM is booting up. Loading OS...
  */

──────────────────────────────────────────────────────────────
[Key Concepts Tested]
  ✓ Two parent fields passed via super(brand, model)
  ✓ Child-specific field (ram) initialized separately
  ✓ Partial override — turnOff() still inherited unchanged
""",

    "P9": """
╔══════════════════════════════════════════════════════════════╗
║  P9. Worker and Developer (Abstract)                         ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Create an abstract class Worker with field name and abstract method work().
Create a class Developer that extends Worker and implements work().

──────────────────────────────────────────────────────────────
[Answer — Java Code]

  abstract class Worker {
      String name;
      String department;

      Worker(String name, String department) {
          this.name       = name;
          this.department = department;
      }

      // Every worker must work — but HOW depends on the job type
      abstract void work();

      // Shared behavior for all workers
      void clockIn() {
          System.out.println(name + " clocked in to " + department + ".");
      }

      void clockOut() {
          System.out.println(name + " clocked out.");
      }
  }

  class Developer extends Worker {

      String programmingLanguage;

      Developer(String name, String programmingLanguage) {
          super(name, "Engineering");
          this.programmingLanguage = programmingLanguage;
      }

      @Override
      void work() {
          System.out.println(name + " is writing "
                             + programmingLanguage + " code and fixing bugs.");
      }
  }

  class Designer extends Worker {
      Designer(String name) { super(name, "Design"); }

      @Override
      void work() {
          System.out.println(name + " is creating UI mockups in Figma.");
      }
  }

  public class Main {
      public static void main(String[] args) {
          Developer dev = new Developer("Sara", "Java");
          Designer  des = new Designer("Tom");

          dev.clockIn();
          dev.work();
          dev.clockOut();

          des.clockIn();
          des.work();

          // Abstract class reference list:
          Worker[] team = { dev, des };
          System.out.println("\\n--- Daily standup ---");
          for (Worker w : team) {
              w.work();   // polymorphic — each calls their own version
          }
      }
  }

  /* Expected Output:
       Sara clocked in to Engineering.
       Sara is writing Java code and fixing bugs.
       Sara clocked out.
       Tom clocked in to Design.
       Tom is creating UI mockups in Figma.
       --- Daily standup ---
       Sara is writing Java code and fixing bugs.
       Tom is creating UI mockups in Figma.
  */

──────────────────────────────────────────────────────────────
[Key Concepts Tested]
  ✓ Abstract class with mix of abstract and concrete methods
  ✓ Shared methods (clockIn, clockOut) inherited by all workers
  ✓ Polymorphic array of Worker references
""",

    "P10": """
╔══════════════════════════════════════════════════════════════╗
║  P10. Notification and EmailNotification                     ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Create a class Notification with method send().
Create a class EmailNotification that extends Notification and overrides send().
In main, create a Notification reference to an EmailNotification object
and call send(). (This demonstrates runtime polymorphism.)

──────────────────────────────────────────────────────────────
[Answer — Java Code]

  class Notification {
      String message;

      Notification(String message) {
          this.message = message;
      }

      void send() {
          System.out.println("[Notification] Sending: " + message);
      }
  }

  class EmailNotification extends Notification {
      String emailAddress;

      EmailNotification(String message, String emailAddress) {
          super(message);
          this.emailAddress = emailAddress;
      }

      @Override
      void send() {
          System.out.println("[Email] To: " + emailAddress
                             + " | Message: " + message);
      }
  }

  class SMSNotification extends Notification {
      String phoneNumber;

      SMSNotification(String message, String phoneNumber) {
          super(message);
          this.phoneNumber = phoneNumber;
      }

      @Override
      void send() {
          System.out.println("[SMS] To: " + phoneNumber
                             + " | Message: " + message);
      }
  }

  public class Main {
      public static void main(String[] args) {
          // KEY DEMO: Parent reference → Child object
          Notification n1 = new EmailNotification("Your order shipped!", "user@mail.com");
          Notification n2 = new SMSNotification("OTP: 4821", "+994501234567");

          n1.send();   // EmailNotification's send() runs
          n2.send();   // SMSNotification's send() runs

          // Same method call → different behavior based on object type
          // This is the definition of runtime polymorphism
          Notification[] alerts = { n1, n2 };
          System.out.println("\\n--- Sending all notifications ---");
          for (Notification n : alerts) {
              n.send();
          }
      }
  }

  /* Expected Output:
       [Email] To: user@mail.com | Message: Your order shipped!
       [SMS]   To: +994501234567 | Message: OTP: 4821
       --- Sending all notifications ---
       [Email] To: user@mail.com | Message: Your order shipped!
       [SMS]   To: +994501234567 | Message: OTP: 4821
  */

──────────────────────────────────────────────────────────────
[Key Concepts Tested]
  ✓ Parent reference pointing to child object
  ✓ Runtime polymorphism — compiler sees Notification, JVM runs child's send()
  ✓ Array of parent type holding mixed child objects
""",

    "P11": """
╔══════════════════════════════════════════════════════════════╗
║  P11. Book and EBook                                         ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Create a class Book with fields title and author, and method displayInfo().
Create a class EBook that extends Book, adds field fileSize,
and overrides displayInfo().

──────────────────────────────────────────────────────────────
[Answer — Java Code]

  class Book {
      String title;
      String author;
      int    year;

      Book(String title, String author, int year) {
          this.title  = title;
          this.author = author;
          this.year   = year;
      }

      void displayInfo() {
          System.out.println("Title : " + title);
          System.out.println("Author: " + author);
          System.out.println("Year  : " + year);
      }
  }

  class EBook extends Book {
      double fileSizeMB;
      String format;      // PDF, EPUB, MOBI, etc.

      EBook(String title, String author, int year,
            double fileSizeMB, String format) {
          super(title, author, year);
          this.fileSizeMB = fileSizeMB;
          this.format     = format;
      }

      @Override
      void displayInfo() {
          super.displayInfo();              // reuse Book's output
          System.out.println("Format: " + format);
          System.out.println("Size  : " + fileSizeMB + " MB");
      }
  }

  public class Main {
      public static void main(String[] args) {
          Book  b  = new Book("Clean Code", "Robert Martin", 2008);
          EBook eb = new EBook("Effective Java", "Joshua Bloch", 2018, 4.2, "PDF");

          System.out.println("=== Physical Book ===");
          b.displayInfo();

          System.out.println("\\n=== E-Book ===");
          eb.displayInfo();
      }
  }

  /* Expected Output:
       === Physical Book ===
       Title : Clean Code
       Author: Robert Martin
       Year  : 2008

       === E-Book ===
       Title : Effective Java
       Author: Joshua Bloch
       Year  : 2018
       Format: PDF
       Size  : 4.2 MB
  */

──────────────────────────────────────────────────────────────
[Key Concepts Tested]
  ✓ super.displayInfo() to avoid repeating code
  ✓ Child extending parent with additional fields
  ✓ super() constructor with multiple arguments
""",

    "P12": """
╔══════════════════════════════════════════════════════════════╗
║  P12. Payment and CardPayment (Interface)                    ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Create an interface Payment with method pay(double amount).
Create a class CardPayment that implements Payment.
Print a message showing the amount paid.

──────────────────────────────────────────────────────────────
[Answer — Java Code]

  // ── Interface ──────────────────────────────────────────────
  interface Payment {
      void pay(double amount);       // implicitly public and abstract

      // Default method (Java 8+) — optional, can be overridden
      default void printReceipt(double amount) {
          System.out.println("Receipt: $" + amount + " processed.");
      }
  }

  // ── Implementations ────────────────────────────────────────
  class CardPayment implements Payment {
      String cardNumber;

      CardPayment(String cardNumber) {
          this.cardNumber = cardNumber;
      }

      @Override
      public void pay(double amount) {
          System.out.println("Card ending in " + cardNumber.substring(cardNumber.length() - 4)
                             + " charged $" + amount);
          printReceipt(amount);     // calls the default interface method
      }
  }

  class CashPayment implements Payment {
      @Override
      public void pay(double amount) {
          System.out.println("Cash payment of $" + amount + " received.");
      }
  }

  class PayPalPayment implements Payment {
      String email;
      PayPalPayment(String email) { this.email = email; }

      @Override
      public void pay(double amount) {
          System.out.println("PayPal (" + email + ") sent $" + amount);
      }
  }

  public class Main {
      public static void main(String[] args) {
          Payment p1 = new CardPayment("1234567890123456");
          Payment p2 = new CashPayment();
          Payment p3 = new PayPalPayment("user@email.com");

          p1.pay(99.99);
          p2.pay(50.00);
          p3.pay(149.50);
      }
  }

  /* Expected Output:
       Card ending in 3456 charged $99.99
       Receipt: $99.99 processed.
       Cash payment of $50.0 received.
       PayPal (user@email.com) sent $149.5
  */

──────────────────────────────────────────────────────────────
[Key Concepts Tested]
  ✓ Interface syntax and implementation
  ✓ Multiple classes implementing the same interface
  ✓ Interface reference (Payment p1 = new CardPayment(...))
  ✓ Default interface method (Java 8+)
""",

    "P13": """
╔══════════════════════════════════════════════════════════════╗
║  P13. User and AdminUser                                     ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Create a class User with field username and method login().
Create a class AdminUser that extends User and overrides login()
to print a message for admin access.

──────────────────────────────────────────────────────────────
[Answer — Java Code]

  class User {
      String username;
      String email;

      User(String username, String email) {
          this.username = username;
          this.email    = email;
      }

      void login() {
          System.out.println("[LOGIN] Welcome, " + username + "!");
          System.out.println("        Access level: Standard User");
      }

      void logout() {
          System.out.println("[LOGOUT] " + username + " has logged out.");
      }
  }

  class AdminUser extends User {
      String adminCode;

      AdminUser(String username, String email, String adminCode) {
          super(username, email);
          this.adminCode = adminCode;
      }

      @Override
      void login() {
          System.out.println("[ADMIN LOGIN] Welcome, " + username + "!");
          System.out.println("              Access level: ADMINISTRATOR");
          System.out.println("              Admin code verified: " + adminCode);
      }

      void deleteUser(String targetUsername) {
          System.out.println("[ADMIN ACTION] " + username
                             + " deleted user: " + targetUsername);
      }
  }

  public class Main {
      public static void main(String[] args) {
          User      u = new User("alice", "alice@mail.com");
          AdminUser a = new AdminUser("superadmin", "admin@system.com", "ADM-2024");

          u.login();
          System.out.println();
          a.login();
          a.deleteUser("alice");
          a.logout();    // inherited from User

          // Runtime polymorphism:
          User ref = new AdminUser("root", "root@sys.com", "ROOT-001");
          ref.login();   // AdminUser's login() runs
      }
  }

──────────────────────────────────────────────────────────────
[Key Concepts Tested]
  ✓ Overriding login() with more detailed admin output
  ✓ Child-specific method deleteUser() not in parent
  ✓ Inherited logout() from User
""",

    "P14": """
╔══════════════════════════════════════════════════════════════╗
║  P14. Course and OnlineCourse                                ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Create a class Course with fields courseName and duration, and method showDetails().
Create a class OnlineCourse that extends Course, adds field platform,
and overrides showDetails().

──────────────────────────────────────────────────────────────
[Answer — Java Code]

  class Course {
      String courseName;
      int    durationHours;
      String instructor;

      Course(String courseName, int durationHours, String instructor) {
          this.courseName    = courseName;
          this.durationHours = durationHours;
          this.instructor    = instructor;
      }

      void showDetails() {
          System.out.println("Course    : " + courseName);
          System.out.println("Duration  : " + durationHours + " hours");
          System.out.println("Instructor: " + instructor);
      }
  }

  class OnlineCourse extends Course {
      String platform;
      String url;

      OnlineCourse(String courseName, int durationHours,
                   String instructor, String platform, String url) {
          super(courseName, durationHours, instructor);
          this.platform = platform;
          this.url      = url;
      }

      @Override
      void showDetails() {
          super.showDetails();
          System.out.println("Platform  : " + platform);
          System.out.println("URL       : " + url);
      }
  }

  public class Main {
      public static void main(String[] args) {
          Course c = new Course("Data Structures", 40, "Dr. Smith");
          OnlineCourse oc = new OnlineCourse("Java OOP", 30, "Prof. Lee",
                                             "Udemy", "udemy.com/java-oop");

          System.out.println("== In-Person Course ==");
          c.showDetails();

          System.out.println("\\n== Online Course ==");
          oc.showDetails();
      }
  }

──────────────────────────────────────────────────────────────
[Key Concepts Tested]
  ✓ super() with three arguments
  ✓ super.showDetails() to avoid repeating the base info
  ✓ Extending with two new fields
""",

    "P15": """
╔══════════════════════════════════════════════════════════════╗
║  P15. Appliance and WashingMachine                           ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Create a class Appliance with method operate().
Create a class WashingMachine that extends Appliance and overrides operate().
Also call the parent version inside the child method using super.operate().

──────────────────────────────────────────────────────────────
[Answer — Java Code]

  class Appliance {
      String brand;
      int    powerWatts;

      Appliance(String brand, int powerWatts) {
          this.brand      = brand;
          this.powerWatts = powerWatts;
      }

      void operate() {
          System.out.println(brand + " appliance is connected and drawing "
                             + powerWatts + "W of power.");
      }

      void turnOff() {
          System.out.println(brand + " appliance has been turned off.");
      }
  }

  class WashingMachine extends Appliance {
      int  capacityKg;
      String currentMode;

      WashingMachine(String brand, int powerWatts, int capacityKg) {
          super(brand, powerWatts);
          this.capacityKg  = capacityKg;
          this.currentMode = "Normal Wash";
      }

      @Override
      void operate() {
          super.operate();    // Calls Appliance's operate() FIRST
          System.out.println("Washing Machine (" + capacityKg + "kg) "
                             + "is running in [" + currentMode + "] mode.");
          System.out.println("Estimated time: 45 minutes.");
      }

      void setMode(String mode) {
          this.currentMode = mode;
          System.out.println("Mode changed to: " + mode);
      }
  }

  public class Main {
      public static void main(String[] args) {
          WashingMachine wm = new WashingMachine("LG", 2000, 8);

          wm.operate();
          System.out.println();
          wm.setMode("Quick Wash");
          wm.operate();
          wm.turnOff();
      }
  }

  /* Expected Output:
       LG appliance is connected and drawing 2000W of power.
       Washing Machine (8kg) is running in [Normal Wash] mode.
       Estimated time: 45 minutes.

       Mode changed to: Quick Wash
       LG appliance is connected and drawing 2000W of power.
       Washing Machine (8kg) is running in [Quick Wash] mode.
       Estimated time: 45 minutes.
       LG appliance has been turned off.
  */

──────────────────────────────────────────────────────────────
[Key Concepts Tested]
  ✓ super.operate() — explicit call to parent's method inside override
  ✓ Extending parent with child-specific state (currentMode)
  ✓ Inherited turnOff() method
""",

    "P16": """
╔══════════════════════════════════════════════════════════════╗
║  P16. Ticket and VIPTicket                                   ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Create a class Ticket with field price and method getPrice().
Create a class VIPTicket that extends Ticket, adds field extraCharge,
and overrides getPrice().

──────────────────────────────────────────────────────────────
[Answer — Java Code]

  class Ticket {
      String eventName;
      String seat;
      double price;

      Ticket(String eventName, String seat, double price) {
          this.eventName = eventName;
          this.seat      = seat;
          this.price     = price;
      }

      double getPrice() {
          return price;
      }

      void printTicket() {
          System.out.println("Event : " + eventName);
          System.out.println("Seat  : " + seat);
          System.out.println("Price : $" + getPrice());
      }
  }

  class VIPTicket extends Ticket {
      double extraCharge;
      String vipPerks;

      VIPTicket(String eventName, String seat, double price,
                double extraCharge, String vipPerks) {
          super(eventName, seat, price);
          this.extraCharge = extraCharge;
          this.vipPerks    = vipPerks;
      }

      @Override
      double getPrice() {
          return price + extraCharge;   // base price + VIP surcharge
      }

      @Override
      void printTicket() {
          super.printTicket();
          System.out.println("VIP Perks: " + vipPerks);
      }
  }

  public class Main {
      public static void main(String[] args) {
          Ticket    t1 = new Ticket("Concert", "B-12", 50.0);
          VIPTicket t2 = new VIPTicket("Concert", "VIP-01", 50.0,
                                       150.0, "Backstage pass + Dinner");

          System.out.println("== Standard Ticket ==");
          t1.printTicket();

          System.out.println("\\n== VIP Ticket ==");
          t2.printTicket();

          // Polymorphism
          Ticket ref = new VIPTicket("Gala", "VIP-02", 100.0, 200.0, "Meet & Greet");
          System.out.println("\\nGala VIP price: $" + ref.getPrice()); // 300.0
      }
  }

──────────────────────────────────────────────────────────────
[Key Concepts Tested]
  ✓ getPrice() override combining parent price + extra charge
  ✓ printTicket() override using super.printTicket()
  ✓ Polymorphic price calculation
""",

    "P17": """
╔══════════════════════════════════════════════════════════════╗
║  P17. Message and SMSMessage                                 ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Create a class Message with field content and method send().
Create a class SMSMessage that extends Message, adds field phoneNumber,
and overrides send().

──────────────────────────────────────────────────────────────
[Answer — Java Code]

  class Message {
      String content;
      String sender;

      Message(String content, String sender) {
          this.content = content;
          this.sender  = sender;
      }

      void send() {
          System.out.println("[MESSAGE] From: " + sender
                             + " | Content: " + content);
      }

      void log() {
          System.out.println("[LOG] Message sent by " + sender + " at " + java.time.LocalTime.now());
      }
  }

  class SMSMessage extends Message {
      String phoneNumber;

      SMSMessage(String content, String sender, String phoneNumber) {
          super(content, sender);
          this.phoneNumber = phoneNumber;
      }

      @Override
      void send() {
          System.out.println("[SMS] To: " + phoneNumber
                             + " | From: " + sender
                             + " | Text: " + content);
      }
  }

  class PushNotification extends Message {
      String appName;
      PushNotification(String content, String sender, String appName) {
          super(content, sender);
          this.appName = appName;
      }

      @Override
      void send() {
          System.out.println("[PUSH] App: " + appName
                             + " | " + sender + ": " + content);
      }
  }

  public class Main {
      public static void main(String[] args) {
          Message       m  = new Message("Hello!", "System");
          SMSMessage    sm = new SMSMessage("Your code is 8821", "Bank", "+994551234567");
          PushNotification pn = new PushNotification("Sale 50% off!", "Shop", "ShopApp");

          m.send();
          sm.send();
          pn.send();
      }
  }

──────────────────────────────────────────────────────────────
[Key Concepts Tested]
  ✓ Overriding send() with channel-specific formatting
  ✓ Additional field phoneNumber in child
  ✓ Polymorphic message dispatch
""",

    "P18": """
╔══════════════════════════════════════════════════════════════╗
║  P18. Machine and Printer (Abstract)                         ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Create an abstract class Machine with abstract method start().
Create a class Printer that extends Machine and implements start().

──────────────────────────────────────────────────────────────
[Answer — Java Code]

  abstract class Machine {
      String serialNumber;
      String manufacturer;

      Machine(String serialNumber, String manufacturer) {
          this.serialNumber = serialNumber;
          this.manufacturer = manufacturer;
      }

      // Every machine must be able to start — but HOW is specific
      abstract void start();

      // Every machine can stop — same behavior for all
      void stop() {
          System.out.println("[" + serialNumber + "] Machine powered off.");
      }

      void displayInfo() {
          System.out.println("Serial: " + serialNumber
                             + " | Manufacturer: " + manufacturer);
      }
  }

  class Printer extends Machine {
      int    dpi;         // print resolution
      String paperSize;

      Printer(String serialNumber, String manufacturer, int dpi, String paperSize) {
          super(serialNumber, manufacturer);
          this.dpi       = dpi;
          this.paperSize = paperSize;
      }

      @Override
      void start() {
          System.out.println("[" + serialNumber + "] Printer starting up...");
          System.out.println("  Resolution : " + dpi + " DPI");
          System.out.println("  Paper size : " + paperSize);
          System.out.println("  Status     : Ready to print.");
      }

      void print(String document) {
          System.out.println("[" + serialNumber + "] Printing: " + document);
      }
  }

  class Scanner extends Machine {
      int resolutionDPI;
      Scanner(String serialNumber, String manufacturer, int resolutionDPI) {
          super(serialNumber, manufacturer);
          this.resolutionDPI = resolutionDPI;
      }

      @Override
      void start() {
          System.out.println("[" + serialNumber + "] Scanner warming up at "
                             + resolutionDPI + " DPI. Ready.");
      }
  }

  public class Main {
      public static void main(String[] args) {
          Printer p = new Printer("PRN-001", "HP", 1200, "A4");
          Scanner s = new Scanner("SCN-002", "Canon", 600);

          p.displayInfo();
          p.start();
          p.print("Midterm Answers.pdf");
          p.stop();

          System.out.println();
          s.start();
      }
  }

──────────────────────────────────────────────────────────────
[Key Concepts Tested]
  ✓ Abstract class with abstract + concrete methods
  ✓ start() must be implemented — compiler enforces this
  ✓ stop() and displayInfo() shared without repeating code
""",

    "P19": """
╔══════════════════════════════════════════════════════════════╗
║  P19. Employee and RemoteEmployee                            ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Create a class Employee with fields name and department, and method work().
Create a class RemoteEmployee that extends Employee and overrides work()
to show remote working behavior.

──────────────────────────────────────────────────────────────
[Answer — Java Code]

  class Employee {
      String name;
      String department;
      double salary;

      Employee(String name, String department, double salary) {
          this.name       = name;
          this.department = department;
          this.salary     = salary;
      }

      void work() {
          System.out.println(name + " is working on-site in the "
                             + department + " department.");
      }

      void attendMeeting() {
          System.out.println(name + " is attending a meeting in Conference Room A.");
      }
  }

  class RemoteEmployee extends Employee {
      String city;
      String timezone;

      RemoteEmployee(String name, String department, double salary,
                     String city, String timezone) {
          super(name, department, salary);
          this.city     = city;
          this.timezone = timezone;
      }

      @Override
      void work() {
          System.out.println(name + " is working remotely from " + city
                             + " (" + timezone + ") for the "
                             + department + " department.");
      }

      @Override
      void attendMeeting() {
          System.out.println(name + " is joining the meeting via Zoom from " + city + ".");
      }
  }

  public class Main {
      public static void main(String[] args) {
          Employee e1 = new Employee("Mark", "Sales", 40000);
          RemoteEmployee r1 = new RemoteEmployee("Sara", "Engineering",
                                                  55000, "Baku", "UTC+4");
          RemoteEmployee r2 = new RemoteEmployee("Tom", "Marketing",
                                                  45000, "London", "UTC+1");

          e1.work();
          e1.attendMeeting();

          System.out.println();
          r1.work();
          r1.attendMeeting();

          System.out.println();
          r2.work();

          // Polymorphism — uniform treatment of all employees:
          Employee[] staff = { e1, r1, r2 };
          System.out.println("\\n--- Daily Status ---");
          for (Employee emp : staff) {
              emp.work();
          }
      }
  }

──────────────────────────────────────────────────────────────
[Key Concepts Tested]
  ✓ Overriding work() AND attendMeeting()
  ✓ Additional fields (city, timezone) in child
  ✓ Polymorphic Employee array
""",

    "P20": """
╔══════════════════════════════════════════════════════════════╗
║  P20. Transport and Bus (Interface)                          ║
╚══════════════════════════════════════════════════════════════╝

[Question]
Create an interface Transport with method move().
Create a class Bus that implements Transport.
Add one field routeNumber and print it in move().

──────────────────────────────────────────────────────────────
[Answer — Java Code]

  interface Transport {
      void move();

      // Default method — available to all implementors
      default void stop() {
          System.out.println("Transport has stopped.");
      }

      // Constant — implicitly public static final
      int MAX_SPEED_KMH = 120;
  }

  class Bus implements Transport {
      int    routeNumber;
      String destination;
      int    passengerCount;

      Bus(int routeNumber, String destination) {
          this.routeNumber    = routeNumber;
          this.destination    = destination;
          this.passengerCount = 0;
      }

      @Override
      public void move() {
          System.out.println("Bus #" + routeNumber + " is moving towards "
                             + destination + " with " + passengerCount
                             + " passengers.");
      }

      void boardPassenger(int count) {
          passengerCount += count;
          System.out.println(count + " passengers boarded. Total: " + passengerCount);
      }
  }

  class Taxi implements Transport {
      String driver;
      String licensePlate;

      Taxi(String driver, String licensePlate) {
          this.driver       = driver;
          this.licensePlate = licensePlate;
      }

      @Override
      public void move() {
          System.out.println("Taxi [" + licensePlate + "] driven by "
                             + driver + " is picking up a passenger.");
      }
  }

  public class Main {
      public static void main(String[] args) {
          Bus  b = new Bus(28, "City Center");
          Taxi t = new Taxi("Ahmed", "10-AB-456");

          b.boardPassenger(15);
          b.move();
          b.stop();             // default interface method

          System.out.println();
          t.move();

          // Interface reference — runtime polymorphism:
          Transport[] fleet = { b, t };
          System.out.println("\\n--- All Transport Moving ---");
          for (Transport tr : fleet) {
              tr.move();
          }

          System.out.println("Max speed allowed: " + Transport.MAX_SPEED_KMH + " km/h");
      }
  }

  /* Expected Output:
       15 passengers boarded. Total: 15
       Bus #28 is moving towards City Center with 15 passengers.
       Transport has stopped.

       Taxi [10-AB-456] driven by Ahmed is picking up a passenger.

       --- All Transport Moving ---
       Bus #28 is moving towards City Center with 15 passengers.
       Taxi [10-AB-456] driven by Ahmed is picking up a passenger.
       Max speed allowed: 120 km/h
  */

──────────────────────────────────────────────────────────────
[Key Concepts Tested]
  ✓ Interface implementation
  ✓ Default method in interface (stop)
  ✓ Interface constant (MAX_SPEED_KMH)
  ✓ Polymorphic Transport array
  ✓ Multiple classes implementing the same interface
""",
}

# ─────────────────────────────────────────────────────────────────────────────
#  HELP TEXT
# ─────────────────────────────────────────────────────────────────────────────

HELP_TEXT = """
╔══════════════════════════════════════════════════════════════╗
║            OOP JAVA MIDTERM — STUDY SYSTEM                   ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  THEORETICAL  (10 questions)                                 ║
║  ─────────────────────────────────────────────────────────   ║
║  T1   Runtime vs Compile-time Polymorphism                   ║
║  T2   Method Overloading vs Method Overriding                ║
║  T3   super and this Keywords                                ║
║  T4   Why Can't We Instantiate an Abstract Class?            ║
║  T5   Interface vs Abstract Class                            ║
║  T6   Why Do We Use Access Modifiers?                        ║
║  T7   Parent Reference Pointing to Child Object              ║
║  T8   Encapsulation Is More Than Private Fields              ║
║  T9   Can a Constructor Be Overridden?                       ║
║  T10  What Problem Does Polymorphism Solve?                  ║
║                                                              ║
║  PRACTICAL  (20 questions)                                   ║
║  ─────────────────────────────────────────────────────────   ║
║  P1   Person and Student                                     ║
║  P2   Employee and Manager                                   ║
║  P3   Animal and Bird                                        ║
║  P4   Shape and Rectangle  (Abstract)                        ║
║  P5   Vehicle and Car                                        ║
║  P6   Account and SavingsAccount                             ║
║  P7   Product and DiscountedProduct                          ║
║  P8   Device and Laptop                                      ║
║  P9   Worker and Developer  (Abstract)                       ║
║  P10  Notification and EmailNotification                     ║
║  P11  Book and EBook                                         ║
║  P12  Payment and CardPayment  (Interface)                   ║
║  P13  User and AdminUser                                     ║
║  P14  Course and OnlineCourse                                ║
║  P15  Appliance and WashingMachine                           ║
║  P16  Ticket and VIPTicket                                   ║
║  P17  Message and SMSMessage                                 ║
║  P18  Machine and Printer  (Abstract)                        ║
║  P19  Employee and RemoteEmployee                            ║
║  P20  Transport and Bus  (Interface)                         ║
║                                                              ║
║  HOW TO USE:                                                 ║
║  • Type a question ID:        T1   or   P5                   ║
║  • Type multiple IDs:         T1 T2 P1 P4                    ║
║  • Type 'help' or '?'         to see this menu               ║
║  • Type 'exit' or 'q'         to quit                        ║
╚══════════════════════════════════════════════════════════════╝
"""

# ─────────────────────────────────────────────────────────────────────────────
#  MAIN LOOP
# ─────────────────────────────────────────────────────────────────────────────

def main():
    print(HELP_TEXT)

    while True:
        try:
            print("-" * 64)
            user_input = input("  Enter question ID(s): ").strip().upper()

            if not user_input:
                continue

            if user_input in ("EXIT", "Q", "QUIT"):
                print("\n  Good luck on your exam!\n")
                break

            if user_input in ("HELP", "?", "H"):
                print(HELP_TEXT)
                continue

            ids = user_input.split()

            for qid in ids:
                if qid in midterm_data:
                    print(midterm_data[qid])
                    if len(ids) > 1:
                        time.sleep(0.3)
                else:
                    print(f"\n  '{qid}' not found. Use T1-T10 or P1-P20. Type 'help' for the list.\n")

        except KeyboardInterrupt:
            print("\n\n  Exiting. Good luck!\n")
            break
        except Exception as e:
            print(f"  Error: {e}")


if __name__ == "__main__":
    main()
