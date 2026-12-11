import reactor.core.publisher.Flux;
import reactor.core.scheduler.Scheduler;
import reactor.core.scheduler.Schedulers;

public class ThreadSwitching {
    static String report(String step, Integer value) {
        System.out.println(step + " runs on " + Thread.currentThread().getName());
        return step;
    }

    public static void main(String[] args) {
        Scheduler subscribing = Schedulers.newSingle("subscribing");
        Scheduler publishing = Schedulers.newSingle("publishing");
        Flux.range(1, 1)
                .map(v -> report("first map", v))
                .publishOn(publishing)
                .map(step -> report("second map", 1))
                .subscribeOn(subscribing)
                .map(step -> report("third map", 1))
                .blockLast();
        System.out.println("blocking call returns on " + Thread.currentThread().getName());
        subscribing.dispose();
        publishing.dispose();
    }
}
