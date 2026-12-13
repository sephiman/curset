import { useQuery } from "@tanstack/react-query";
import { getCourse, getExamHistory, getExamHistoryCell, getGlossary } from "@/api/course";
import { scopeKey, useCurrentCourse } from "@/features/courses/CourseContext";

/** The course tree of the course on screen, in its reading language. */
export function useCourseTree() {
  const current = useCurrentCourse();
  return useQuery({
    queryKey: current ? ["course", ...scopeKey(current.scope)] : ["course", "none"],
    queryFn: () => (current ? getCourse(current.scope) : Promise.reject(new Error("No current course"))),
    enabled: !!current,
  });
}

/** The course's glossary in its reading language; cached for the session, it changes on deploy only. */
export function useCourseGlossary() {
  const current = useCurrentCourse();
  return useQuery({
    queryKey: current ? ["glossary", ...scopeKey(current.scope)] : ["glossary", "none"],
    queryFn: () => (current ? getGlossary(current.scope) : Promise.reject(new Error("No current course"))),
    enabled: !!current,
    staleTime: Infinity,
  });
}

/** The official-exam questions per tema; it changes when a new exam is added, so one fetch per session. */
export function useExamHistory() {
  const current = useCurrentCourse();
  return useQuery({
    queryKey: current ? ["exam-history", ...scopeKey(current.scope)] : ["exam-history", "none"],
    queryFn: () => (current ? getExamHistory(current.scope) : Promise.reject(new Error("No current course"))),
    enabled: !!current,
    staleTime: Infinity,
  });
}

/** The questions one exam asked on one tema. */
export function useExamHistoryCell(examId: string, lessonId: string) {
  const current = useCurrentCourse();
  return useQuery({
    queryKey: current ? ["exam-history", ...scopeKey(current.scope), examId, lessonId] : ["exam-history", "none"],
    queryFn: () =>
      current ? getExamHistoryCell(current.scope, examId, lessonId) : Promise.reject(new Error("No current course")),
    enabled: !!current,
    staleTime: Infinity,
  });
}
