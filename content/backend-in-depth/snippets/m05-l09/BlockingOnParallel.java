import java.time.Duration;
import reactor.core.publisher.Mono;
import reactor.core.scheduler.Schedulers;

public class BlockingOnParallel {
    public static void main(String[] args) {
        Mono<Long> blockingInside = Mono.fromCallable(() -> Mono.delay(Duration.ofMillis(10)).block());
        try {
            blockingInside.subscribeOn(Schedulers.parallel()).block();
        } catch (IllegalStateException e) {
            System.out.println("parallel: block rejected");
        }
        System.out.println("bounded elastic: " + blockingInside.subscribeOn(Schedulers.boundedElastic()).block());
    }
}
