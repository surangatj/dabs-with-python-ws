from databricks.bundles.jobs import (
    CronSchedule,
    Job,
    PerformanceTarget,
    Task,
    NotebookTask,
    PipelineTask,
)

job = Job(
    name="jobs_as_code_project_job",
    performance_target=PerformanceTarget.PERFORMANCE_OPTIMIZED,
    schedule=CronSchedule(
        quartz_cron_expression="0 0 8 ? * * *",
        timezone_id="UTC",  # Every day at 8 o'clock in the morning.
    ),
    tasks=[
        Task(
            task_key="notebook_task",
            notebook_task=NotebookTask(notebook_path="src/notebook.ipynb"),
        ),
        Task(
            task_key="pipeline_task",
            pipeline_task=PipelineTask(
                pipeline_id="${resources.pipelines.jobs_as_code_project_pipeline.id}"
            ),
            depends_on=[{"task_key": "notebook_task"}],
        ),
    ],
)