# GitPulse Roadmap 🗺️

GitPulse - Git repository analytics CLI tool

## Current Status (v0.1.0)

✅ **Implemented:**
- Basic CLI with Click
- Git commit history analysis
- Multiple output formats (Table, JSON, Markdown)
- Contributor statistics
- Timeline visualization
- pytest test suite
- GitHub Actions CI/CD
- Full documentation

## Short Term (v0.2.0) - Next 2 weeks

### Features
- [ ] **Language breakdown** - Show which languages dominate the repo
- [ ] **Commit heatmap** - Visual calendar of commit activity
- [ ] **Top contributors** - Rank contributors by commits/lines changed
- [ ] **Branch analysis** - Track branch lifetimes and merge patterns
- [ ] **Tag/Release stats** - Analyze release frequency and timing

### Improvements
- [ ] **Performance** - Cache git data for faster subsequent runs
- [ ] **Progress bars** - Show progress for large repositories
- [ ] **Config file** - Support `.gitpulse.toml` for defaults
- [ ] **Export formats** - Add CSV and HTML output

## Medium Term (v0.3.0) - Next 2 months

### Features
- [ ] **Compare mode** - Compare two repos or two time periods
- [ ] **Trend analysis** - Show velocity changes over time
- [ ] **Issue/PR integration** - Connect to GitHub API for full picture
- [ ] **Team insights** - Identify knowledge silos and bus factor
- [ ] **Code churn** - Track which files change most frequently

### Platform Support
- [ ] **GitLab support** - Works with GitLab repos
- [ ] **Bitbucket support** - Works with Bitbucket repos
- [ ] **Bare repos** - Analyze bare git repositories

## Long Term (v1.0.0) - 6 months

### Advanced Analytics
- [ ] **ML predictions** - Predict contributor burnout, release dates
- [ ] **Sentiment analysis** - Analyze commit message sentiment
- [ ] **Code quality correlation** - Link commits to code quality metrics
- [ ] **Sprint analytics** - Agile/Scrum metrics and insights

### Ecosystem
- [ ] **Web dashboard** - Optional web UI for visualizations
- [ ] **GitHub App** - Native GitHub integration
- [ ] **Slack/Discord bot** - Team notifications and reports
- [ ] **VS Code extension** - In-editor analytics

## Language Rotation 🌐

This project is part of my polyglot showcase:
1. ✅ **Python** (GitPulse) - Current
2. 🦀 **Rust** (Next) - Systems performance tool
3. 🔧 **Go** - Cloud-native CLI
4. ⚡ **TypeScript** - Web-focused tool
5. 💎 **Crystal** - Fast, Ruby-like syntax
6. 🔮 **Elixir** - Concurrent, fault-tolerant

## Contributing

Want to help? Check issues labeled `good first issue` or `help wanted`!

## Changelog

### v0.1.0 (2026-02-23)
- Initial release
- Core analytics functionality
- Full test coverage
- Documentation complete
