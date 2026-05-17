from crewai import Crew, Process
from tasks import generate_task, evaluate_task

crew = Crew(
    tasks=[
        generate_task,
        evaluate_task
    ],
    process=Process.sequential,
    verbose=True,
    memory=False,
    cache=False
)