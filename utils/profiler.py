import timeit
import cProfile

def profile_report():
    print("Timing report generation...")
    print(timeit.timeit("generate_report(11, 'text')", setup="from utils.analysis import generate_report", number=1))
    print("Profiling with cProfile...")
    cProfile.run("generate_report(11, 'text')")
