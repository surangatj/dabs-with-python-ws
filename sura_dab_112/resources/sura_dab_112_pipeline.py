from databricks.bundles.pipelines import Pipeline

sura_dab_112_pipeline = Pipeline.from_dict(
    {
        "name": "sura_dab_112_pipeline",
        "target": "sura_dab_112_${bundle.target}",
        "catalog": "knowit_dabs_python_ws",
        "libraries": [
            {
                "notebook": {
                    "path": "src/dlt_pipeline.ipynb",
                },
            },
        ],
        "configuration": {
            "bundle.sourcePath": "${workspace.file_path}/src",
        },
    }
)
