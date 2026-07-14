# Contributing to Face Recognition AppLock

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to the project.

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Focus on the code, not the person
- Help others learn and grow

## Ways to Contribute

### 1. Report Bugs

**Found a bug?** Open an issue with:
- Clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Screenshots/error messages
- Your environment (OS, Python version, etc.)

**Example:**
```
Title: Face not detected in low light

Description:
When using the app in dim lighting, faces are not detected 
even though they're clearly visible.

Steps to Reproduce:
1. Run in a dark room
2. Click "Add New User"
3. Try to capture face samples

Expected: Face should be detected
Actual: No detection, 0 images captured
```

### 2. Suggest Features

**Have an idea?** Open an issue with:
- Clear feature description
- Use case/benefit
- Possible implementation approach
- Example mockups or diagrams

**Example:**
```
Title: Add PIN verification for additional security

Description:
After face recognition, prompt for PIN to unlock vault.

Benefits:
- Multi-factor authentication
- Prevents unauthorized access even if face is recognized

Implementation:
- Add PIN field to registration
- Hash and store PIN in database
- Prompt for PIN after successful recognition
```

### 3. Improve Documentation

Help improve:
- README.md
- INSTALLATION.md
- USAGE_GUIDE.md
- Code comments
- Docstrings

**How to:**
1. Fork the repository
2. Create a branch: `git checkout -b docs/improvement-name`
3. Make changes
4. Submit a pull request

### 4. Submit Code Changes

#### Prerequisites
- Python 3.8+
- Git
- GitHub account
- Familiarity with the codebase

#### Development Setup

```bash
# 1. Fork the repository on GitHub

# 2. Clone your fork
git clone https://github.com/YOUR_USERNAME/Face_Recognition_based_Access_Control.git
cd Face_Recognition_based_Access_Control

# 3. Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Create a new branch
git checkout -b feature/your-feature-name
```

#### Making Changes

1. **Follow Code Style**
   - Use PEP 8 conventions
   - 4-space indentation
   - Descriptive variable names
   - Add comments for complex logic

2. **Add Docstrings**
   ```python
   def capture_user_images(username):
       """
       Capture facial images for user registration.
       
       Args:
           username (str): The username for face capture
           
       Returns:
           int: Number of images captured
           
       Raises:
           ValueError: If username is empty
       """
   ```

3. **Test Your Changes**
   ```bash
   # Run the application
   python face_lock_ui.py
   
   # Test the specific feature you modified
   # Test edge cases
   # Check error handling
   ```

4. **Commit Changes**
   ```bash
   git add .
   git commit -m "feat: Add new feature description"
   ```

   **Commit message format:**
   - `feat:` for new features
   - `fix:` for bug fixes
   - `docs:` for documentation
   - `refactor:` for code changes
   - `style:` for formatting
   - `test:` for tests

5. **Push to Your Fork**
   ```bash
   git push origin feature/your-feature-name
   ```

#### Creating a Pull Request

1. Go to GitHub and navigate to your fork
2. Click "Compare & pull request"
3. Fill out the PR template:

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update

## How to Test
Steps to verify the changes

## Screenshots (if applicable)
Add screenshots showing the feature

## Checklist
- [ ] Code follows style guidelines
- [ ] Comments added for complex logic
- [ ] Documentation updated
- [ ] No new warnings generated
- [ ] Tested on my machine
```

4. Submit the PR and wait for review

### 5. Code Review Process

**What reviewers look for:**
- Code quality and readability
- Adherence to style guide
- Functionality correctness
- Performance impact
- Security concerns
- Test coverage

**How to respond to feedback:**
- Thank the reviewer
- Make requested changes
- Commit and push updates
- Re-request review when done

## Project Structure

```
Face_Recognition_based_Access_Control/
├── face_lock_ui.py              # Main UI application
├── train_faces.py               # ML model training
├── requirements.txt             # Dependencies
├── README.md                    # Project overview
├── INSTALLATION.md              # Setup guide
├── USAGE_GUIDE.md              # User manual
├── ARCHITECTURE.md              # Technical docs
├── CONTRIBUTING.md              # This file
└── .gitignore                  # Git ignore rules
```

## Feature Development Workflow

### Example: Adding PIN Protection

1. **Create Issue**
   - Title: "Add PIN verification after face recognition"
   - Describe feature and implementation plan

2. **Discuss & Get Approval**
   - Maintainers may suggest improvements
   - Refine approach based on feedback

3. **Create Feature Branch**
   ```bash
   git checkout -b feature/pin-protection
   ```

4. **Implement Feature**
   - Update `face_lock_ui.py` for UI
   - Update `train_faces.py` if needed
   - Add error handling
   - Add comments and docstrings

5. **Test Thoroughly**
   - Test successful PIN entry
   - Test incorrect PIN
   - Test edge cases (empty PIN, special chars)
   - Test integration with existing features

6. **Submit PR**
   - Reference issue: "Fixes #123"
   - Describe implementation
   - Add screenshots

7. **Respond to Feedback**
   - Address comments
   - Make requested changes
   - Update documentation

8. **Merge & Release**
   - PR approved and merged
   - Feature included in next release

## Common Tasks

### Adding a New Feature

```python
# 1. Add UI component in face_lock_ui.py
new_button = tk.Button(
    root, 
    text="New Feature",
    command=new_feature_function
)
new_button.pack()

# 2. Implement the feature
def new_feature_function():
    """
    Description of what this does.
    """
    # Your code here
    pass

# 3. Test it
python face_lock_ui.py
```

### Fixing a Bug

```bash
# 1. Create issue describing the bug
# 2. Create branch
git checkout -b fix/bug-description

# 3. Locate and fix the bug
# 4. Test the fix
# 5. Commit
git commit -m "fix: Fix bug description"

# 6. Submit PR referencing the issue
```

### Updating Documentation

```bash
# 1. Edit the relevant .md file
# 2. Preview markdown locally
# 3. Commit changes
git commit -m "docs: Update documentation"

# 4. Submit PR
```

## Coding Guidelines

### Do's ✅

- ✅ Write clear, descriptive variable names
- ✅ Add comments explaining complex logic
- ✅ Use error handling (try/except)
- ✅ Test before submitting PR
- ✅ Keep functions small and focused
- ✅ Follow PEP 8 style guide
- ✅ Use meaningful commit messages

### Don'ts ❌

- ❌ Don't use abbreviations in variable names
- ❌ Don't ignore error messages
- ❌ Don't submit untested code
- ❌ Don't make multiple unrelated changes
- ❌ Don't commit sensitive data
- ❌ Don't use global variables
- ❌ Don't break existing functionality

## Performance Considerations

When contributing, consider:

1. **Speed**
   - Is the feature responsive?
   - Does it block the UI?
   - Can operations be optimized?

2. **Memory**
   - Does it leak memory?
   - Are large objects cleaned up?
   - Is image processing efficient?

3. **Scalability**
   - Works with many users?
   - Works with many files?
   - Handles edge cases?

## Security Considerations

Before submitting code:

1. **Validate Input**
   - Check username format
   - Verify file paths
   - Sanitize user input

2. **Handle Errors Gracefully**
   - Don't expose sensitive info in errors
   - Log errors securely
   - Provide user-friendly messages

3. **Protect Data**
   - Don't hardcode credentials
   - Use secure file permissions
   - Consider encryption for sensitive data

## Testing Checklist

Before submitting PR, verify:

- [ ] Feature works as described
- [ ] Doesn't break existing features
- [ ] Handles error cases
- [ ] Works with edge cases
- [ ] No console errors
- [ ] No memory leaks
- [ ] Code is well-commented
- [ ] Documentation updated

## Getting Help

- **Questions?** Open an issue with [Question] tag
- **Stuck?** Ask in the issue discussion
- **Need guidance?** Comment on related issues
- **Want feedback?** Submit draft PR

## Recognition

Contributors will be:
- Added to CONTRIBUTORS.md
- Credited in release notes
- Recognized in GitHub insights

## License

By contributing, you agree that your contributions will be licensed under the same license as the project (MIT License).

---

**Thank you for contributing!** 🎉

Your efforts help make this project better for everyone. Whether it's code, documentation, bug reports, or feature ideas, all contributions are valued!

For questions, open an issue or reach out to the maintainers.

Happy coding! 💻
