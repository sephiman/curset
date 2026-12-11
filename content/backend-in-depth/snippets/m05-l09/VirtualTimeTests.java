import java.time.Duration;
import java.util.concurrent.TimeoutException;
import reactor.core.publisher.Mono;
import reactor.test.StepVerifier;

public class VirtualTimeTests {
    public static void main(String[] args) {
        Duration real = StepVerifier.withVirtualTime(() -> Mono.delay(Duration.ofDays(1)))
                .expectSubscription()
                .expectNoEvent(Duration.ofDays(1))
                .expectNext(0L)
                .verifyComplete();
        System.out.println("a one-day delay verified in under a second: " + (real.toSeconds() < 1));

        StepVerifier.withVirtualTime(() -> Mono.never().timeout(Duration.ofHours(1)))
                .expectSubscription()
                .thenAwait(Duration.ofHours(1))
                .expectError(TimeoutException.class)
                .verify();
        System.out.println("timeout fired after one virtual hour");
    }
}
