import java.util.concurrent.atomic.AtomicInteger;
import reactor.core.publisher.Flux;
import reactor.core.publisher.Mono;
import reactor.util.retry.Retry;

public class ErrorsAndRetries {
    public static void main(String[] args) {
        Flux<String> failing = Flux.just("a", "b", "c")
                .map(s -> { if (s.equals("b")) throw new IllegalStateException("boom"); return s; });
        failing.onErrorResume(e -> Flux.just("fallback")).subscribe(v -> System.out.println("resume: " + v));
        failing.onErrorMap(e -> new IllegalArgumentException("wrapped", e))
                .subscribe(v -> System.out.println("map: " + v),
                        e -> System.out.println("map error: " + e.getMessage() + " <- " + e.getCause().getMessage()));

        AtomicInteger subscriptions = new AtomicInteger();
        Mono<String> flaky = Mono.defer(() -> Mono.<String>error(new IllegalStateException("try " + subscriptions.incrementAndGet())));
        flaky.retryWhen(Retry.max(2)).subscribe(
                v -> System.out.println("value " + v),
                e -> System.out.println("retry error: " + e.getMessage() + " after " + subscriptions.get() + " subscriptions"));
        subscriptions.set(0);
        flaky.retryWhen(Retry.max(2).onRetryExhaustedThrow((spec, signal) -> signal.failure()))
                .subscribe(v -> {}, e -> System.out.println("last failure: " + e.getMessage()));
    }
}
