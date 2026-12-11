public class FlagFields {
    static class Order {
        private boolean shipped;
        private boolean cancelled;

        void markShipped() {
            shipped = true;
        }

        void markCancelled() {
            cancelled = true;
        }

        String status() {
            if (cancelled) {
                return "CANCELLED";
            }
            return shipped ? "SHIPPED" : "CREATED";
        }

        @Override
        public String toString() {
            return "shipped=" + shipped + ", cancelled=" + cancelled;
        }
    }

    public static void main(String[] args) {
        Order order = new Order();
        order.markShipped();
        order.markCancelled();
        System.out.println(order);
        System.out.println(order.status());
    }
}
