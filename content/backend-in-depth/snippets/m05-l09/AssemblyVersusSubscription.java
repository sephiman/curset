import java.util.concurrent.atomic.AtomicInteger;
import reactor.core.publisher.Flux;
import reactor.core.publisher.Mono;

public class AssemblyVersusSubscription {
    public static void main(String[] args) {
        AtomicInteger calls = new AtomicInteger();
        Flux<Integer> cold = Flux.defer(() -> Flux.just(calls.incrementAndGet()));
        System.out.println("assembled, calls=" + calls.get());
        cold.subscribe(v -> System.out.println("first subscriber " + v));
        cold.subscribe(v -> System.out.println("second subscriber " + v));

        Mono<Integer> captured = Mono.just(calls.incrementAndGet());
        System.out.println("just captured at assembly, calls=" + calls.get());
        captured.subscribe(v -> System.out.println("third subscriber " + v));
        captured.subscribe(v -> System.out.println("fourth subscriber " + v));

        Flux<String> source = Flux.just("a", "b");
        source.map(String::toUpperCase);
        source.subscribe(v -> System.out.println("result of the unchained map: " + v));
    }
}
