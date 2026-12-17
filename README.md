
# OASIS CI/CD Test Repository

This repository is created to test the OASIS Intelligent CI/CD Integration system.

## Purpose

- Test automatic GitHub Actions workflow execution
- Verify unit testing before OASIS analysis
- Detect inefficient code patterns
- Test energy smell detection
- Test optimization candidate generation
- Test developer Skip or Optimize decisions
- Verify optimized code and create a Pull Request

## Test Scenarios

1. Push normal code and verify CI passes.
2. Push inefficient code and verify OASIS analysis runs.
3. Choose Skip Optimization and verify original code continues.
4. Choose Optimize and verify candidate generation.
5. Verify optimized code passes unit tests.
6. Confirm original code is never automatically overwritten.

## Technology

- Python
- Pytest
- GitHub Actions
- OASIS
