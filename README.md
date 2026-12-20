# RoboNav Project

**Live website:** https://huggingface.co/spaces/RoboNav/RoboNav-Website

**GitHub:** https://github.com/ai-lab-project/RoboNav

An AI Lab project comparing Greedy Best-First Search (GBFS) and A* in a grid-based autonomous robot navigation environment.

## Project overview

The full program uses React and Three.js for the interface and the **actual Python search functions** for calculations. A web worker loads Pyodide, a browser-based Python runtime, then invokes `public/python/robonav.py`. The worker returns JSON results to React. This is not a JavaScript reimplementation of the algorithms, and it does not require a FastAPI backend, Vercel or a GPU service.

- Overview with a procedural, animated 3D robot
- Mission Control: interactive grid, selectable A*/GBFS, Manhattan/Euclidean heuristics, random maps, detour map, editable walls and endpoints
- 2D/3D simulator with automatic search and robot playback, speed, pause, timeline and reset
- Comparison Lab: the same map and heuristic, synchronized playback, path costs and explored nodes
- Standalone Jupyter Notebook included with source files

The theme uses dark navy surfaces and cyan routes. The grid legend labels free cells, obstacles, explored cells, route, start, goal and robot.

## Project files

| File | Purpose |
|---|---|
| public/python/robonav.py | Canonical Python engine used by the application |
| original/original_group_project.py | The supplied original Python code, preserved unchanged |
| notebooks/RoboNav_Project.ipynb | Standalone notebook with the exact same engine and Matplotlib/Pandas visualizations |
| src/App.jsx | React navigation, controls, simulation and comparison pages |
| src/GridView.jsx | Grid rendering, state and semantic colors |
| src/RobotScene.jsx | Procedural Three.js hero robot and 3D arena |
| public/engine-worker.js | Pyodide browser worker |
| tests/test_engine.py | Algorithm correctness and source parity tests |

The code adapts the supplied NumPy grid to native lists for the browser, supports variable grid dimensions and optional Euclidean heuristic, and adds ordered search events for playback. Default Manhattan GBFS and A* retain the original heap priority rules, tie-breaking and path reconstruction. Original code has not been replaced or modified.

## Run locally (Windows PowerShell or macOS/Linux)

Install Node.js 20 or newer first.

```sh
npm ci
npm run dev
```

Open the localhost URL printed in the terminal. It may take a few seconds for the Python runtime to initialize on the first load. All Python runtime files are automatically copied into the project during the build and are served locally, rather than fetched from a third-party CDN.

Run the built version locally:

```sh
npm run build
npm run preview
```

The generated `dist/` directory contains the complete static website, including the Python runtime and source. Serve it through HTTP; do not double-click index.html using file://, since browsers restrict workers and WebAssembly in that situation.

## Automatic deployment from GitHub

The existing GitHub repository **ai-lab-project/RoboNav** is the source of truth.
The same Hugging Face Space **RoboNav/RoboNav-Website** hosts the compiled
website. No additional GitHub repository, Space or GitHub Pages site is necessary.

### One-time setup

1. Create a fine-grained Hugging Face access token that has write access to
   the existing Space. Keep it private.
2. In the GitHub repository, open Settings > Secrets and variables > Actions.
   Create a new repository secret named `HF_TOKEN` and paste the token.
3. Commit this complete source tree to the repository's `main` branch,
   including the hidden `.github/workflows/sync-to-hub.yml` file.
4. In GitHub, open Actions > Deploy RoboNav Project to Hugging Face. The
   workflow runs automatically on pushes to main; you can also select
   Run workflow and choose main for an initial deployment.

GitHub Actions checks the Python tests, installs the locked Node dependencies
and builds the React website with its bundled Pyodide Python runtime. The
deployment script copies the Static Space README to the build, validates the
generated files, and publishes `dist/` to the existing Hugging Face Space.
The Hugging Face URL stays unchanged.

After the first successful deployment, simply edit the source and commit/push
to main. You do not need to upload a ZIP to Hugging Face again. Do not commit
`node_modules/`, `dist/`, generated Pyodide files or any access token.

If a deployment fails, the previously deployed website remains available
unless the failure occurs after the upload. Open the Actions run to inspect
the test, build or authentication error. The Space serves `index.html` from
the deployed build without running a Python backend or a second npm build.

## Jupyter Notebook

```sh
python -m pip install -r requirements.txt
jupyter notebook notebooks/RoboNav_Project.ipynb
```

All search functions are embedded in the notebook, so it can also be taken separately from the repository. Matplotlib is used for notebook charts and the animation; Three.js performs website visualization instead. The original uploaded project stays in the original/ directory for comparison.

## Testing

```sh
npm run test:python
npm run build
```

The Python checks compare default path, cost, nodes and frontier with the supplied implementation, validate A* against BFS on multiple solvable maps, verify no-path, empty-map and start-equals-goal cases.

Metrics are actual Python timings and can vary from run to run and device to device.

The 3D rendering requires WebGL; where it is unavailable, the 2D grid remains usable.
