# PortFolio-Pulse

A CLI tool that helps freelancers and developers track time spent on specific terminal-based tasks or projects without a complex GUI. Users can start and stop timers for specific project tags, and the tool saves entries into a simple JSON flat file. It generates clean, human-readable summary reports of hours worked per project for the week or month, enabling better billing accuracy and productivity analysis directly from the command line.

## Table of Contents

- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Modules](#modules)
- [Future Work](#future-work)
- [License](#license)

## Installation

```bash
git clone <repo-url>
cd portfolio-pulse
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Run the main entry point to start PortFolio-Pulse.

## Project Structure

```
├── cli.py
├── tracker.py
├── storage.py
├── reports.py
├── utils.py
├── requirements.txt
└── README.md
```

## Modules

- **entrypoint**: Core module for entrypoint functionality.
- **core**: Core module for core functionality.
- **persistence**: Core module for persistence functionality.
- **analytics**: Core module for analytics functionality.
- **utils**: Core module for utils functionality.

## Future Work

- [ ] Add comprehensive test suite
- [ ] Implement CI/CD pipeline
- [ ] Add Docker support
- [ ] Improve error handling and edge cases
- [ ] Add configuration documentation
- [ ] Performance optimization

## License

This project is licensed under the MIT License.
