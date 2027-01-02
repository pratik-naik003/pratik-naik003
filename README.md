### Open Source Contributions

<!-- OSS_PRS_START -->
**199 merged** · **29 open** · **136 reviewed** across **29 repositories**

| Organization | Repositories | Merged | Open | Reviewed |
|---|---|---:|---:|---:|
| [kubeflow](https://github.com/kubeflow) | `mcp-server`, `mcp-apache-spark-history-server`, `kale`, `pipelines` (+10) | [90](https://github.com/pulls?q=is%3Apr+author%3Apratik-naik003+org%3Akubeflow+is%3Amerged) | [23](https://github.com/pulls?q=is%3Apr+author%3Apratik-naik003+org%3Akubeflow+is%3Aopen) | [136](https://github.com/pulls?q=is%3Apr+reviewed-by%3Apratik-naik003+org%3Akubeflow+-author%3Apratik-naik003) |
| [kubescape](https://github.com/kubescape) | `kubescape`, `node-agent`, `operator`, `cel-admission-library` (+4) | [79](https://github.com/pulls?q=is%3Apr+author%3Apratik-naik003+org%3Akubescape+is%3Amerged) | [2](https://github.com/pulls?q=is%3Apr+author%3Apratik-naik003+org%3Akubescape+is%3Aopen) | - |
| [Project-HAMi](https://github.com/Project-HAMi) | `HAMi`, `HAMi-core`, `website`, `HAMi-WebUI` | [29](https://github.com/pulls?q=is%3Apr+author%3Apratik-naik003+org%3AProject-HAMi+is%3Amerged) | [1](https://github.com/pulls?q=is%3Apr+author%3Apratik-naik003+org%3AProject-HAMi+is%3Aopen) | - |
| [sgl-project](https://github.com/sgl-project) | `sglang` | [1](https://github.com/pulls?q=is%3Apr+author%3Apratik-naik003+org%3Asgl-project+is%3Amerged) | - | - |
| [meshery](https://github.com/meshery) | `meshery` | - | [2](https://github.com/pulls?q=is%3Apr+author%3Apratik-naik003+org%3Ameshery+is%3Aopen) | - |
| [deepchem](https://github.com/deepchem) | `deepchem` | - | [1](https://github.com/pulls?q=is%3Apr+author%3Apratik-naik003+org%3Adeepchem+is%3Aopen) | - |

<details>
<summary><b>kubeflow (90 merged, 23 open)</b></summary>

| PR | Repo | Title | Status |
|---|---|---|---|
| [#14725](https://github.com/kubeflow/pipelines/pull/14725) | `pipelines` | fix: describe the task states KFP actually returns | merged |
| [#14722](https://github.com/kubeflow/pipelines/pull/14722) | `pipelines` | fix(backend): keep watching a run while it is paused | merged |
| [#14720](https://github.com/kubeflow/pipelines/pull/14720) | `pipelines` | fix(sdk): only clean up auto-created local workspaces | merged |
| [#1128](https://github.com/kubeflow/sdk/pull/1128) | `sdk` | chore(deps): support kfp 2.18.x in pipelines extra | merged |
| [#317](https://github.com/kubeflow/mcp-apache-spark-history-server/pull/317) | `mcp-apache-spark-history-server` | fix(tools): validate negative and non-positive numeric parameters | merged |
| [#306](https://github.com/kubeflow/mcp-apache-spark-history-server/pull/306) | `mcp-apache-spark-history-server` | fix(tools): forward stage quantiles and validate inputs | merged |
| [#304](https://github.com/kubeflow/mcp-apache-spark-history-server/pull/304) | `mcp-apache-spark-history-server` | fix(tools): validate list_sql_executions sort_by | merged |
| [#3224](https://github.com/kubeflow/spark-operator/pull/3224) | `spark-operator` | fix:reject an invalid GPU spec in SparkApplication | merged |
| [#301](https://github.com/kubeflow/mcp-apache-spark-history-server/pull/301) | `mcp-apache-spark-history-server` | feat(tools): publish sort argument enums | merged |
| [#298](https://github.com/kubeflow/mcp-apache-spark-history-server/pull/298) | `mcp-apache-spark-history-server` | docs: update Slack channel to #kubeflow-spark-on-kubernetes and add community links | merged |
| [#362](https://github.com/kubeflow/docs-agent/pull/362) | `docs-agent` | bug(frontend): support CommonMark fence info strings in formatChatMarkdown | merged |
| [#4545](https://github.com/kubeflow/website/pull/4545) | `website` | community: replace Docs Agent call with Agents Working Group call | merged |
| [#359](https://github.com/kubeflow/docs-agent/pull/359) | `docs-agent` | bug(frontend): accept agent subpaths in local demo mock_server.py | merged |
| [#269](https://github.com/kubeflow/mcp-apache-spark-history-server/pull/269) | `mcp-apache-spark-history-server` | docs: simplify README and extract configuration guide | merged |
| [#266](https://github.com/kubeflow/mcp-apache-spark-history-server/pull/266) | `mcp-apache-spark-history-server` | fix(tools): handle None numeric fields in executor metrics summary | merged |
| [#264](https://github.com/kubeflow/mcp-apache-spark-history-server/pull/264) | `mcp-apache-spark-history-server` | docs: add contributors section to README | merged |
| [#218](https://github.com/kubeflow/blog/pull/218) | `blog` | Add Kubeflow MCP Server v0.2 Release Blog | merged |
| [#315](https://github.com/kubeflow/docs-agent/pull/315) | `docs-agent` | docs: add Contributors section to README.md | merged |
| [#639](https://github.com/kubeflow/mcp-server/pull/639) | `mcp-server` | chore(docs): update Slack and meeting links across community files | merged |
| [#260](https://github.com/kubeflow/mcp-apache-spark-history-server/pull/260) | `mcp-apache-spark-history-server` | test(cli): add unit tests for apps and executors commands | merged |
| [#1050](https://github.com/kubeflow/kale/pull/1050) | `kale` | feat: support CPU limits for a step | merged |
| [#4496](https://github.com/kubeflow/trainer/pull/4496) | `trainer` | fix(docs): fix invalid runtime YAML examples | merged |
| [#4497](https://github.com/kubeflow/trainer/pull/4497) | `trainer` | fix(docs): fix broken runtime-patches links and list OptimizationJob CRD | merged |
| [#421](https://github.com/kubeflow/mcp-server/pull/421) | `mcp-server` | chore(ci): add supply-chain checks to the release workflow | merged |
| [#585](https://github.com/kubeflow/mcp-server/pull/585) | `mcp-server` | chore(docs): clean up and simplify README | merged |
| [#4416](https://github.com/kubeflow/trainer/pull/4416) | `trainer` | fix: cover TrainJob lookup failure | merged |
| [#561](https://github.com/kubeflow/mcp-server/pull/561) | `mcp-server` | feat(pipelines): create pipelines and manage experiments New tools | merged |
| [#4427](https://github.com/kubeflow/trainer/pull/4427) | `trainer` | fix(docs): use v2.4.0 in the installation and Data Cache guides | merged |
| [#531](https://github.com/kubeflow/mcp-server/pull/531) | `mcp-server` | fix(docs): add contributors section to README | merged |
| [#468](https://github.com/kubeflow/mcp-server/pull/468) | `mcp-server` | feat(pipelines): add pipelines client module | merged |
| [#4362](https://github.com/kubeflow/trainer/pull/4362) | `trainer` | fix: cover existing ServiceAccount handling | merged |
| [#1032](https://github.com/kubeflow/kale/pull/1032) | `kale` | fix(frontend): don't save invalid or duplicate step names | merged |
| [#1030](https://github.com/kubeflow/kale/pull/1030) | `kale` | feat: add step memory limits and show only GPU limits as a GPU request | merged |
| [#35](https://github.com/kubeflow/semantic-operator/pull/35) | `semantic-operator` | Reject trailing } or ] after REST request body | merged |
| [#446](https://github.com/kubeflow/mcp-server/pull/446) | `mcp-server` | fix: bump the runtime base image to python:3.12.15-slim | merged |
| [#320](https://github.com/kubeflow/mcp-server/pull/320) | `mcp-server` | fix(trainer): validate Hugging Face model and dataset references in fine_tune | merged |
| [#378](https://github.com/kubeflow/mcp-server/pull/378) | `mcp-server` | fix(test): cover _detect_platform in planning | merged |
| [#425](https://github.com/kubeflow/mcp-server/pull/425) | `mcp-server` | feat(trainer): report per-step status in get_training_job | merged |
| [#319](https://github.com/kubeflow/mcp-server/pull/319) | `mcp-server` | fix(trainer): validate container image references before submission | merged |
| [#384](https://github.com/kubeflow/mcp-server/pull/384) | `mcp-server` | fix(test): add unit tests for _build_runtime_patch | merged |
| [#424](https://github.com/kubeflow/mcp-server/pull/424) | `mcp-server` | chore(docs): define the mutation authorization and safety model | merged |
| [#423](https://github.com/kubeflow/mcp-server/pull/423) | `mcp-server` | feat(core): add trace ids to logs and stop duplicating the tool span | merged |
| [#420](https://github.com/kubeflow/mcp-server/pull/420) | `mcp-server` | fix: run Kubernetes E2E tests against the built runtime image | merged |
| [#417](https://github.com/kubeflow/mcp-server/pull/417) | `mcp-server` | fix: clarify optional GitHub token usage and manual release recovery | merged |
| [#380](https://github.com/kubeflow/mcp-server/pull/380) | `mcp-server` | fix(test): add unit tests for setup_logging | merged |
| [#376](https://github.com/kubeflow/mcp-server/pull/376) | `mcp-server` | fix(test): cover _check_k8s_version in planning | merged |
| [#382](https://github.com/kubeflow/mcp-server/pull/382) | `mcp-server` | fix(test): add unit tests for register_resources | merged |
| [#318](https://github.com/kubeflow/mcp-server/pull/318) | `mcp-server` | fix(trainer): validate service_account_name and report denied accounts | merged |
| [#1027](https://github.com/kubeflow/kale/pull/1027) | `kale` | fix(frontend): validate experiment names the way KFP does | merged |
| [#1025](https://github.com/kubeflow/kale/pull/1025) | `kale` | fix(frontend): keep non-Kale tags when updating a cell's Kale tags | merged |
| [#1002](https://github.com/kubeflow/kale/pull/1002) | `kale` | fix: map the --docker_image CLI flag to the base_image config field | merged |
| [#981](https://github.com/kubeflow/kale/pull/981) | `kale` | fix(backend): report a clear error when pipeline parameter names collide | merged |
| [#3204](https://github.com/kubeflow/spark-operator/pull/3204) | `spark-operator` | fix: name the actual flag in TLS setup errors | merged |
| [#986](https://github.com/kubeflow/kale/pull/986) | `kale` | fix: allow comments in the pipeline-metrics cell | merged |
| [#984](https://github.com/kubeflow/kale/pull/984) | `kale` | fix: accept negative numbers in pipeline parameters | merged |
| [#14484](https://github.com/kubeflow/pipelines/pull/14484) | `pipelines` | chore(sdk): correct typos and normalize TODO comment formatting | merged |
| [#14482](https://github.com/kubeflow/pipelines/pull/14482) | `pipelines` | fix(sdk): display pipeline version IDs in get-version and create-version | merged |
| [#982](https://github.com/kubeflow/kale/pull/982) | `kale` | fix: run the Playwright UI tests in CI | merged |
| [#258](https://github.com/kubeflow/mcp-server/pull/258) | `mcp-server` | fix: use VALIDATION_ERROR for invalid model ID in estimate_resources | merged |
| [#272](https://github.com/kubeflow/mcp-server/pull/272) | `mcp-server` | fix(docs): document Kubeflow Trainer prerequisites | merged |
| [#206](https://github.com/kubeflow/mcp-server/pull/206) | `mcp-server` | fix: use lazy formatting for config warning logs | merged |
| [#3200](https://github.com/kubeflow/spark-operator/pull/3200) | `spark-operator` | test: add unit tests for SumResourceList | merged |
| [#244](https://github.com/kubeflow/mcp-server/pull/244) | `mcp-server` | fix: add truncation metadata to get_training_events | merged |
| [#281](https://github.com/kubeflow/mcp-server/pull/281) | `mcp-server` | fix: validate training job status filters | merged |
| [#276](https://github.com/kubeflow/mcp-server/pull/276) | `mcp-server` | fix: validate resources_per_node before submitting training jobs | merged |
| [#270](https://github.com/kubeflow/mcp-server/pull/270) | `mcp-server` | fix(docs): document persona-specific MCP Inspector commands | merged |
| [#208](https://github.com/kubeflow/mcp-server/pull/208) | `mcp-server` | feat(trainer): add pagination metadata to listed jobs | merged |
| [#256](https://github.com/kubeflow/mcp-server/pull/256) | `mcp-server` | fix: validate controller namespace before Kubernetes lookup | merged |
| [#253](https://github.com/kubeflow/mcp-server/pull/253) | `mcp-server` | fix: reset semantic embedding cache when tool registry changes | merged |
| [#3209](https://github.com/kubeflow/spark-operator/pull/3209) | `spark-operator` | fix: default the retry interval when the webhook has not set it | merged |
| [#285](https://github.com/kubeflow/mcp-server/pull/285) | `mcp-server` | fix: fail closed when the policy file cannot be loaded | merged |
| [#14475](https://github.com/kubeflow/pipelines/pull/14475) | `pipelines` | fix(sdk): handle canceled runs in wait_for_run_completion | merged |
| [#14477](https://github.com/kubeflow/pipelines/pull/14477) | `pipelines` | fix(sdk): default recurring run listing to user namespace | merged |
| [#213](https://github.com/kubeflow/mcp-server/pull/213) | `mcp-server` | fix: validate wait target statuses | merged |
| [#215](https://github.com/kubeflow/mcp-server/pull/215) | `mcp-server` | fix: validate server log levels | merged |
| [#210](https://github.com/kubeflow/mcp-server/pull/210) | `mcp-server` | fix: report zero lines for empty logs | merged |
| [#961](https://github.com/kubeflow/internal-acls/pull/961) | `internal-acls` | Add pratik-naik003 as Kubeflow org member | merged |
| [#163](https://github.com/kubeflow/mcp-server/pull/163) | `mcp-server` | fix: validate discovery resource names | merged |
| [#165](https://github.com/kubeflow/mcp-server/pull/165) | `mcp-server` | fix: validate monitoring job names | merged |
| [#151](https://github.com/kubeflow/mcp-server/pull/151) | `mcp-server` | fix: prefer project-local configuration | merged |
| [#142](https://github.com/kubeflow/mcp-server/pull/142) | `mcp-server` | fix: handle non-mapping YAML config | merged |
| [#146](https://github.com/kubeflow/mcp-server/pull/146) | `mcp-server` | fix: document KUBEFLOW_MCP_INSTRUCTION_TIER environment variable | merged |
| [#144](https://github.com/kubeflow/mcp-server/pull/144) | `mcp-server` | fix: make CLI serve example copyable | merged |
| [#140](https://github.com/kubeflow/mcp-server/pull/140) | `mcp-server` | fix: preserve OTLP endpoint query parameters | merged |
| [#129](https://github.com/kubeflow/mcp-server/pull/129) | `mcp-server` | fix: clarify update training job confirmation | merged |
| [#131](https://github.com/kubeflow/mcp-server/pull/131) | `mcp-server` | fix: clarify log format default | merged |
| [#133](https://github.com/kubeflow/mcp-server/pull/133) | `mcp-server` | fix: correct OpenTelemetry install warning | merged |
| [#124](https://github.com/kubeflow/mcp-server/pull/124) | `mcp-server` | fix: correct MCP_TRANSPORT default | merged |
| [#127](https://github.com/kubeflow/mcp-server/pull/127) | `mcp-server` | fix: correct OpenTelemetry installation command | merged |
| [#125](https://github.com/kubeflow/mcp-server/pull/125) | `mcp-server` | fix: remove unavailable agent command docs | merged |
| [#444](https://github.com/kubeflow/mcp-server/pull/444) | `mcp-server` | chore(test): verify a CPU TrainJob reaches completion in E2E | open |
| [#1094](https://github.com/kubeflow/testing/pull/1094) | `testing` | feat: add reusable contributor-report composite action | open |
| [#424](https://github.com/kubeflow/docs-agent/pull/424) | `docs-agent` | test(mcp): add unit tests for embeddings_client.py | open |
| [#16996](https://github.com/kubeflow/pipelines/pull/16996) | `pipelines` | fix(frontend): allow optional run parameters without defaults. Fixes #16995 | open |
| [#319](https://github.com/kubeflow/mcp-apache-spark-history-server/pull/319) | `mcp-apache-spark-history-server` | feat(tools): add quantiles to list_stages and publish AWS platform_type enum | open |
| [#1001](https://github.com/kubeflow/sdk/pull/1001) | `sdk` | chore(optimizer): add unit tests for OptimizerClient | open |
| [#420](https://github.com/kubeflow/docs-agent/pull/420) | `docs-agent` | bug(frontend): discard active session on Clear Chat instead of saving it | open |
| [#422](https://github.com/kubeflow/docs-agent/pull/422) | `docs-agent` | bug(frontend): restore saved persona from localStorage on init | open |
| [#752](https://github.com/kubeflow/mcp-server/pull/752) | `mcp-server` | feat(semantic): add Kubeflow Semantic Operator client | open |
| [#321](https://github.com/kubeflow/mcp-apache-spark-history-server/pull/321) | `mcp-apache-spark-history-server` | fix(cli): validate --sort and --limit flags on list commands | open |
| [#788](https://github.com/kubeflow/mcp-server/pull/788) | `mcp-server` | feat(core): add Agent Skills package and skill:// resources | open |
| [#750](https://github.com/kubeflow/mcp-server/pull/750) | `mcp-server` | feat(pipelines): keep task details and archived logs accessible after pods are del... | open |
| [#422](https://github.com/kubeflow/mcp-server/pull/422) | `mcp-server` | feat(core): report Kubernetes 409 conflicts with a CONFLICT error | open |
| [#3343](https://github.com/kubeflow/spark-operator/pull/3343) | `spark-operator` | docs: add contributors section to README | open |
| [#898](https://github.com/kubeflow/mpi-operator/pull/898) | `mpi-operator` | docs: add Contributors section to README.md | open |
| [#4529](https://github.com/kubeflow/trainer/pull/4529) | `trainer` | chore(test): add unit tests for coscheduling handlers and reconciler builders | open |
| [#456](https://github.com/kubeflow/mcp-server/pull/456) | `mcp-server` | feat(core): trace Kubernetes API calls through urllib3 | open |
| [#4360](https://github.com/kubeflow/trainer/pull/4360) | `trainer` | fix: cover cache namespace resolution fallback | open |
| [#40](https://github.com/kubeflow/semantic-operator/pull/40) | `semantic-operator` | planner: add bounded Boolean filters and null operators | open |
| [#39](https://github.com/kubeflow/semantic-operator/pull/39) | `semantic-operator` | fix: target time grains explicitly | open |
| [#38](https://github.com/kubeflow/semantic-operator/pull/38) | `semantic-operator` | fix: Reject unsupported NULLIF guards | open |
| [#37](https://github.com/kubeflow/semantic-operator/pull/37) | `semantic-operator` | fix: Skip engine credentials for SQL planning | open |
| [#4454](https://github.com/kubeflow/website/pull/4454) | `website` | fix: add Makefile local setup commands | open |

</details>

<details>
<summary><b>kubescape (79 merged, 2 open)</b></summary>

| PR | Repo | Title | Status |
|---|---|---|---|
| [#222](https://github.com/kubescape/kubescape.io/pull/222) | `kubescape.io` | docs: streamline README.md and add contributors section | merged |
| [#1337](https://github.com/kubescape/node-agent/pull/1337) | `node-agent` | fix(hostfimsensor): wait for FIM exports on shutdown | merged |
| [#255](https://github.com/kubescape/cel-admission-library/pull/255) | `cel-admission-library` | docs: add Contributors section to README | merged |
| [#1335](https://github.com/kubescape/node-agent/pull/1335) | `node-agent` | fix(healthmanager): stop server when context ends | merged |
| [#252](https://github.com/kubescape/cel-admission-library/pull/252) | `cel-admission-library` | feat: add CEL policies for C-0090 and C-0091 (migration batch 15) | merged |
| [#250](https://github.com/kubescape/cel-admission-library/pull/250) | `cel-admission-library` | feat: add CEL policy for C-0239 (migration batch 16) | merged |
| [#1331](https://github.com/kubescape/node-agent/pull/1331) | `node-agent` | fix(containerwatcher): stop EOL handler on watcher shutdown | merged |
| [#594](https://github.com/kubescape/storage/pull/594) | `storage` | test(sbom): add unit tests for legacy Syft SBOM decoding paths | merged |
| [#593](https://github.com/kubescape/storage/pull/593) | `storage` | test: add unit tests for ContainerProfile status helpers, IsComplete, and IsIgnore... | merged |
| [#1141](https://github.com/kubescape/regolibrary/pull/1141) | `regolibrary` | docs: add Contributors section to README | merged |
| [#228](https://github.com/kubescape/headlamp-plugin/pull/228) | `headlamp-plugin` | docs: add Contributors section to README.md | merged |
| [#668](https://github.com/kubescape/operator/pull/668) | `operator` | test: add unit tests for container profile helpers, rule failure accessors, and ut... | merged |
| [#674](https://github.com/kubescape/operator/pull/674) | `operator` | test(telemetry): cover work classification, observers, and log filtering | merged |
| [#1345](https://github.com/kubescape/node-agent/pull/1345) | `node-agent` | docs(readme): add Contributors section | merged |
| [#684](https://github.com/kubescape/operator/pull/684) | `operator` | docs: add Contributors section to README.md | merged |
| [#670](https://github.com/kubescape/operator/pull/670) | `operator` | test(objectcache): add unit tests for cache wrappers and mock fixture | merged |
| [#1333](https://github.com/kubescape/node-agent/pull/1333) | `node-agent` | fix(containerwatcher): stop tracers during shutdown | merged |
| [#6960](https://github.com/kubescape/kubescape/pull/6960) | `kubescape` | test(watch): add unit tests for rename detection and snapshot helpers | merged |
| [#1306](https://github.com/kubescape/node-agent/pull/1306) | `node-agent` | test(utils): add unit tests for IsSensitivePath, GetFileSize and CurrentDir | merged |
| [#1308](https://github.com/kubescape/node-agent/pull/1308) | `node-agent` | test(rulecreator): add unit tests for RuleCreatorImpl CRUD and lookup methods | merged |
| [#1304](https://github.com/kubescape/node-agent/pull/1304) | `node-agent` | test(adapters): add unit tests for ProcfsFailureSetter, PtraceAdapter and RandomXA... | merged |
| [#6884](https://github.com/kubescape/kubescape/pull/6884) | `kubescape` | test(reportcrypto): add unit tests for network identifier rewriting and decryption | merged |
| [#6195](https://github.com/kubescape/kubescape/pull/6195) | `kubescape` | test(diff): add unit tests for incompatibleScopeReasons | merged |
| [#6145](https://github.com/kubescape/kubescape/pull/6145) | `kubescape` | test(cautils): add unit tests for Terraform local module path helpers | merged |
| [#6194](https://github.com/kubescape/kubescape/pull/6194) | `kubescape` | test(fleet): add unit tests for matrix cell status and tie-breaking helpers | merged |
| [#6135](https://github.com/kubescape/kubescape/pull/6135) | `kubescape` | test(pss): add unit tests for Pod Security Standards check helpers | merged |
| [#6134](https://github.com/kubescape/kubescape/pull/6134) | `kubescape` | test(rbacgraph): add unit tests for serviceAccountImpersonationTargets | merged |
| [#6071](https://github.com/kubescape/kubescape/pull/6071) | `kubescape` | test(policytest): add unit tests for CEL scaffold generator | merged |
| [#6078](https://github.com/kubescape/kubescape/pull/6078) | `kubescape` | test(diff): add unit tests for coverage gap and risk helpers | merged |
| [#6081](https://github.com/kubescape/kubescape/pull/6081) | `kubescape` | test(rbacgraph): add unit tests for canEditBinding | merged |
| [#5854](https://github.com/kubescape/kubescape/pull/5854) | `kubescape` | test(version): add unit tests for color output helpers | merged |
| [#5853](https://github.com/kubescape/kubescape/pull/5853) | `kubescape` | test(scancontract): add unit tests for contract digest helpers | merged |
| [#5855](https://github.com/kubescape/kubescape/pull/5855) | `kubescape` | test(diff): add unit tests for report scope and normalization helpers | merged |
| [#5672](https://github.com/kubescape/kubescape/pull/5672) | `kubescape` | test(cautils): add unit tests for Terraform expression type helpers | merged |
| [#5668](https://github.com/kubescape/kubescape/pull/5668) | `kubescape` | test(fixhandler): add unit tests for rescan metadata helpers | merged |
| [#5666](https://github.com/kubescape/kubescape/pull/5666) | `kubescape` | test(fixhandler): add unit tests for YAML operation parser | merged |
| [#5674](https://github.com/kubescape/kubescape/pull/5674) | `kubescape` | test(update): add unit tests for color output helpers | merged |
| [#5670](https://github.com/kubescape/kubescape/pull/5670) | `kubescape` | test(scancontract): add unit tests for validation helpers | merged |
| [#1150](https://github.com/kubescape/node-agent/pull/1150) | `node-agent` | test(rulemanager): add unit tests for GenericRuleFailure | merged |
| [#592](https://github.com/kubescape/operator/pull/592) | `operator` | fix(mainhandler): validate Kubescape CronJob update/delete params and add unit tests | merged |
| [#1158](https://github.com/kubescape/node-agent/pull/1158) | `node-agent` | test(metricsmanager): add unit tests for MetricsNoop | merged |
| [#594](https://github.com/kubescape/operator/pull/594) | `operator` | fix(restapihandler): propagate pool invocation errors in HandleActionRequest and a... | merged |
| [#596](https://github.com/kubescape/operator/pull/596) | `operator` | fix(utils): guard nil config in NewSessionObj and add typesutils unit tests | merged |
| [#1156](https://github.com/kubescape/node-agent/pull/1156) | `node-agent` | test(ebpf): add unit tests for ProcfsEvent accessors | merged |
| [#1154](https://github.com/kubescape/node-agent/pull/1154) | `node-agent` | test(storage): add unit tests for WithKnownChecksum and KnownChecksumFromContext | merged |
| [#1152](https://github.com/kubescape/node-agent/pull/1152) | `node-agent` | test(rulebindingmanager): add unit tests for notifier and rule binding equality | merged |
| [#1134](https://github.com/kubescape/node-agent/pull/1134) | `node-agent` | test(syftutil): add unit tests for parallelism, diskUsage and document converters | merged |
| [#1132](https://github.com/kubescape/node-agent/pull/1132) | `node-agent` | test(dnscache): add unit tests for DnsCacheImpl | merged |
| [#1138](https://github.com/kubescape/node-agent/pull/1138) | `node-agent` | test(rulepolicy): add unit tests for RulePolicyReporter | merged |
| [#1140](https://github.com/kubescape/node-agent/pull/1140) | `node-agent` | test(processtree): add unit tests for exec, fork and exit event conversion | merged |
| [#1136](https://github.com/kubescape/node-agent/pull/1136) | `node-agent` | test(hostsensormanager): add unit tests for kernelversion, security and kubelet he... | merged |
| [#5326](https://github.com/kubescape/kubescape/pull/5326) | `kubescape` | test(lsp): add unit tests for LSP command and ClaimStdout | merged |
| [#1127](https://github.com/kubescape/node-agent/pull/1127) | `node-agent` | test(utils): add unit tests for open flags, label parsing, rulepolicy and k8s helpers | merged |
| [#564](https://github.com/kubescape/operator/pull/564) | `operator` | fix(mainhandler): close readiness probe response bodies per iteration and add tests | merged |
| [#5328](https://github.com/kubescape/kubescape/pull/5328) | `kubescape` | test(scan): add unit tests for contract provenance helpers | merged |
| [#570](https://github.com/kubescape/operator/pull/570) | `operator` | fix(utils): guard nil errors and fields in SetOperatorCommandStatus and add tests | merged |
| [#562](https://github.com/kubescape/operator/pull/562) | `operator` | fix(admission): scan all ownerReferences in ReplicaSet/Job resolution and add unit... | merged |
| [#1129](https://github.com/kubescape/node-agent/pull/1129) | `node-agent` | test(adapters): add unit tests for rule failure metadata adapters | merged |
| [#568](https://github.com/kubescape/operator/pull/568) | `operator` | fix(mainhandler): guard nil delay and respect ctx cancellation in HandleCommandRes... | merged |
| [#1123](https://github.com/kubescape/node-agent/pull/1123) | `node-agent` | test(celparse): add unit tests for generic CEL list parser | merged |
| [#566](https://github.com/kubescape/operator/pull/566) | `operator` | fix(admission): guard non-positive RulesUpdater interval, add Stop, and add unit t... | merged |
| [#1121](https://github.com/kubescape/node-agent/pull/1121) | `node-agent` | test(contextdetection): add unit tests for MntnsRegistry and context detectors | merged |
| [#1125](https://github.com/kubescape/node-agent/pull/1125) | `node-agent` | test(watcher): add unit tests for MakeEventKey and WatchResource | merged |
| [#5331](https://github.com/kubescape/kubescape/pull/5331) | `kubescape` | test(printer): add unit tests for jsonStream framing and sticky errors | merged |
| [#4757](https://github.com/kubescape/kubescape/pull/4757) | `kubescape` | test(cautils): add unit tests for typed Terraform resource conversion | merged |
| [#4697](https://github.com/kubescape/kubescape/pull/4697) | `kubescape` | test(networkpolicy): cover safePort int32 bounds | merged |
| [#4699](https://github.com/kubescape/kubescape/pull/4699) | `kubescape` | test(networkpolicy): cover combined selector mismatch | merged |
| [#4695](https://github.com/kubescape/kubescape/pull/4695) | `kubescape` | test(scancontract): cover minimum version equality | merged |
| [#4692](https://github.com/kubescape/kubescape/pull/4692) | `kubescape` | test(scancontract): cover timeout boundary validation | merged |
| [#4674](https://github.com/kubescape/kubescape/pull/4674) | `kubescape` | test(docs): cover OpenAPI documentation handlers | merged |
| [#4493](https://github.com/kubescape/kubescape/pull/4493) | `kubescape` | test(getter): add unit tests for control identifier matching | merged |
| [#4495](https://github.com/kubescape/kubescape/pull/4495) | `kubescape` | test(getter): add unit tests for default control inputs | merged |
| [#4491](https://github.com/kubescape/kubescape/pull/4491) | `kubescape` | test(cautils): add unit tests for scan-contract provenance helpers | merged |
| [#4480](https://github.com/kubescape/kubescape/pull/4480) | `kubescape` | test: cover deterministic skipped workload ordering | merged |
| [#4478](https://github.com/kubescape/kubescape/pull/4478) | `kubescape` | test: cover vulnerability fix availability combinations | merged |
| [#4459](https://github.com/kubescape/kubescape/pull/4459) | `kubescape` | test: cover vulnerability finding severity ordering | merged |
| [#4461](https://github.com/kubescape/kubescape/pull/4461) | `kubescape` | test: cover deterministic vulnerability finding order | merged |
| [#4455](https://github.com/kubescape/kubescape/pull/4455) | `kubescape` | fix: apply image scan severity filters | merged |
| [#4457](https://github.com/kubescape/kubescape/pull/4457) | `kubescape` | test: cover Negligible severity filtering in vulnerability exposure | merged |
| [#672](https://github.com/kubescape/operator/pull/672) | `operator` | test(remediators): cover StatefulSet and DaemonSet workload paths | open |
| [#226](https://github.com/kubescape/headlamp-plugin/pull/226) | `headlamp-plugin` | fix(common): persist falsy values in sessionStorage | open |

</details>

<details>
<summary><b>Project-HAMi (29 merged, 1 open)</b></summary>

| PR | Repo | Title | Status |
|---|---|---|---|
| [#624](https://github.com/Project-HAMi/HAMi-core/pull/624) | `HAMi-core` | fix(cuda): log cuMemPoolGetAttribute with typed reads on success | merged |
| [#4039](https://github.com/Project-HAMi/HAMi/pull/4039) | `HAMi` | fix(webhook): guard RemoteGPU visible-devices annotations | merged |
| [#4041](https://github.com/Project-HAMi/HAMi/pull/4041) | `HAMi` | fix(webhook): guard MetaX, Mthreads, and AWS Neuron annotations on pods HAMi places | merged |
| [#4010](https://github.com/Project-HAMi/HAMi/pull/4010) | `HAMi` | fix(scheduler): do not charge core quota for Metax sGPU online pods at admission | merged |
| [#4017](https://github.com/Project-HAMi/HAMi/pull/4017) | `HAMi` | fix(scheduler): refuse GPUReservation on cordoned GPUs | merged |
| [#3979](https://github.com/Project-HAMi/HAMi/pull/3979) | `HAMi` | fix(scheduler): skip unreadable pods in gang restore and superpod totals | merged |
| [#3978](https://github.com/Project-HAMi/HAMi/pull/3978) | `HAMi` | fix(kunlun): reject invalid vxpu-memory requests instead of trimming or defaulting | merged |
| [#3976](https://github.com/Project-HAMi/HAMi/pull/3976) | `HAMi` | fix(metax): ignore stale QoS cache for a pod's own containers on an idle card | merged |
| [#1061](https://github.com/Project-HAMi/website/pull/1061) | `website` | fix(manifest-generator): fix desktop layout overflow and row alignment | merged |
| [#1063](https://github.com/Project-HAMi/website/pull/1063) | `website` | fix(home): fix hero diagram layout on 997px-1240px viewports | merged |
| [#3878](https://github.com/Project-HAMi/HAMi/pull/3878) | `HAMi` | fix(ascend): check UUID, capacity, and mutex before mode compatibility in Fit | merged |
| [#3855](https://github.com/Project-HAMi/HAMi/pull/3855) | `HAMi` | fix(enflame): reject invalid drs-gcu and gcu-memory requests in GenerateResourceRe... | merged |
| [#519](https://github.com/Project-HAMi/HAMi-core/pull/519) | `HAMi-core` | fix(hook): guard NULL dlopen and real_dlsym in CUDA and NVML loaders | merged |
| [#3818](https://github.com/Project-HAMi/HAMi/pull/3818) | `HAMi` | test(remotegpu): cover Lupine metrics HTTP fetch | merged |
| [#3775](https://github.com/Project-HAMi/HAMi/pull/3775) | `HAMi` | test(enflame): add unit tests for MutateAdmission mirroring and selectProfileByReq... | merged |
| [#504](https://github.com/Project-HAMi/HAMi-core/pull/504) | `HAMi-core` | fix(vulkan): snapshot dispatch entries under a fork-safe lock | merged |
| [#3773](https://github.com/Project-HAMi/HAMi/pull/3773) | `HAMi` | test(hygon): add unit tests for NodeCleanUp, IsHygonRequest, and prefix matching | merged |
| [#3746](https://github.com/Project-HAMi/HAMi/pull/3746) | `HAMi` | test(enflame): add unit tests for DRS parsing and custom info helpers | merged |
| [#3769](https://github.com/Project-HAMi/HAMi/pull/3769) | `HAMi` | test(metax): add unit tests for sGPU GetNodeDevices, node locks, and PatchAnnotations | merged |
| [#3771](https://github.com/Project-HAMi/HAMi/pull/3771) | `HAMi` | test(ascend): fix node lock tests and add NodeCleanUp unit test | merged |
| [#502](https://github.com/Project-HAMi/HAMi-core/pull/502) | `HAMi-core` | fix(vulkan): guard NULL pointers and VK_NULL_HANDLE in layer entry points | merged |
| [#499](https://github.com/Project-HAMi/HAMi-core/pull/499) | `HAMi-core` | fix(build): handle spaces in Makefile checkout path | merged |
| [#3749](https://github.com/Project-HAMi/HAMi/pull/3749) | `HAMi` | test(amd): add unit tests for node lock, cleanup, and resource usage | merged |
| [#3751](https://github.com/Project-HAMi/HAMi/pull/3751) | `HAMi` | test(device): add unit tests for DeviceInfo DeepCopy and PodManager UpdatePodDevice | merged |
| [#3613](https://github.com/Project-HAMi/HAMi/pull/3613) | `HAMi` | test(iluvatar): fix core-insufficient Fit test and add missing unit tests | merged |
| [#3615](https://github.com/Project-HAMi/HAMi/pull/3615) | `HAMi` | test(tecorigin): add unit tests for TecoDevices lifecycle and admission methods | merged |
| [#3554](https://github.com/Project-HAMi/HAMi/pull/3554) | `HAMi` | test(vastai): add unit tests for ScoreNode | merged |
| [#3568](https://github.com/Project-HAMi/HAMi/pull/3568) | `HAMi` | test(kunlun): add unit tests for KunlunDevices methods | merged |
| [#3563](https://github.com/Project-HAMi/HAMi/pull/3563) | `HAMi` | test(metax): fix MetaxSDevices AddResourceUsage test and add PatchAnnotations tests | merged |
| [#454](https://github.com/Project-HAMi/HAMi-WebUI/pull/454) | `HAMi-WebUI` | docs(providers): add Cambricon MLU and MetaX provider guides | open |

</details>

<details>
<summary><b>sgl-project (1 merged)</b></summary>

| PR | Repo | Title | Status |
|---|---|---|---|
| [#47601](https://github.com/sgl-project/sglang/pull/47601) | `sglang` | [Test] model_loader: Cover unindexed Mistral shard filtering | merged |

</details>

<details>
<summary><b>meshery (2 open)</b></summary>

| PR | Repo | Title | Status |
|---|---|---|---|
| [#24925](https://github.com/meshery/meshery/pull/24925) | `meshery` | [mesheryctl] Guard nil spreadsheet and properties in GetSheetIDFromTitle | open |
| [#24875](https://github.com/meshery/meshery/pull/24875) | `meshery` | [Server] Add unit tests for server/helpers/utils | open |

</details>

<details>
<summary><b>deepchem (1 open)</b></summary>

| PR | Repo | Title | Status |
|---|---|---|---|
| [#4569](https://github.com/deepchem/deepchem/pull/4569) | `deepchem` | Remove legacy optimizer imports and update to Keras 3 compatible optimizers | open |

</details>
<!-- OSS_PRS_END -->
