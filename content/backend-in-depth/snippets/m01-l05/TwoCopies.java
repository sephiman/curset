public class TwoCopies {
    static class Account {
        private long balance;

        Account(long balance) {
            this.balance = balance;
        }

        synchronized boolean withdraw(long amount) {
            if (balance < amount) {
                return false;
            }
            balance -= amount;
            return true;
        }
    }

    public static void main(String[] args) {
        Account first = new Account(100);
        Account second = new Account(100);
        long withdrawn = 0;
        if (first.withdraw(80)) {
            withdrawn += 80;
        }
        if (second.withdraw(80)) {
            withdrawn += 80;
        }
        System.out.println("withdrawn " + withdrawn + " from a balance of 100");
        System.out.println(first.withdraw(80));
    }
}
