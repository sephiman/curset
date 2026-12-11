import java.util.Objects;

public class CompactInvariant {
    record Money(long cents) {
        Money {
            if (cents < 0) {
                throw new IllegalArgumentException("cents must not be negative: " + cents);
            }
        }

        Money minus(Money other) {
            return new Money(cents - other.cents);
        }
    }

    record Customer(String name) {
        Customer {
            Objects.requireNonNull(name, "name must not be null");
            name = name.strip();
        }
    }

    public static void main(String[] args) {
        System.out.println(new Money(500).minus(new Money(200)));
        try {
            new Money(500).minus(new Money(800));
        } catch (IllegalArgumentException e) {
            System.out.println(e.getMessage());
        }
        System.out.println(new Customer("  Ana "));
        try {
            new Customer(null);
        } catch (NullPointerException e) {
            System.out.println(e.getMessage());
        }
    }
}
