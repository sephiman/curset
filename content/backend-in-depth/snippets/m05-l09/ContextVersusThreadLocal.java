import reactor.core.publisher.Mono;
import reactor.core.scheduler.Schedulers;

public class ContextVersusThreadLocal {
    static final ThreadLocal<String> USER = new ThreadLocal<>();

    public static void main(String[] args) {
        Mono<String> read = Mono.deferContextual(ctx -> Mono.just("context=" + ctx.getOrDefault("user", "none")));
        System.out.println(read.contextWrite(ctx -> ctx.put("user", "alice")).block());
        System.out.println(Mono.just("x").contextWrite(ctx -> ctx.put("user", "alice")).flatMap(v -> read).block());

        USER.set("alice");
        Mono<String> both = Mono.deferContextual(ctx ->
                Mono.just("context=" + ctx.get("user") + ", thread-local value=" + USER.get()));
        System.out.println(both.subscribeOn(Schedulers.single()).contextWrite(ctx -> ctx.put("user", "alice")).block());
    }
}
