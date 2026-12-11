public class OrderLifecycle {
    sealed interface State permits Created, Paid, Shipped, Cancelled {}
    record Created() implements State {}
    record Paid(long cents) implements State {}
    record Shipped(String tracking) implements State {}
    record Cancelled(String reason) implements State {}
    sealed interface Event permits Pay, Ship, Cancel {}
    record Pay(long cents) implements Event {}
    record Ship(String tracking) implements Event {}
    record Cancel(String reason) implements Event {}
    static State next(State state, Event event) {
        return switch (state) {
            case Created c -> switch (event) {
                case Pay p -> new Paid(p.cents());
                case Cancel x -> new Cancelled(x.reason());
                case Ship s -> throw new IllegalStateException("cannot ship a Created order");
            };
            case Paid p -> switch (event) {
                case Ship s -> new Shipped(s.tracking());
                case Cancel x -> new Cancelled(x.reason());
                case Pay q -> throw new IllegalStateException("already Paid");
            };
            case Shipped s -> throw new IllegalStateException("Shipped is final");
            case Cancelled c -> throw new IllegalStateException("Cancelled is final");
        };
    }
    public static void main(String[] args) {
        State state = new Created();
        state = next(state, new Pay(1200));
        System.out.println(state);
        state = next(state, new Ship("ES123"));
        System.out.println(state);
        try {
            next(state, new Cancel("late"));
        } catch (IllegalStateException e) {
            System.out.println(e.getMessage());
        }
    }
}
