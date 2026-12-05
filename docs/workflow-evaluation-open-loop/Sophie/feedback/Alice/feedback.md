# Week 10 · Alice's feedback on Sophie's workflow

## 1. Workflow execution experience

I tested the workflow using OpenLoop as our common test project in ChatGPT/Codex on Windows. I followed the master prompt and templates to extract project information, select key messages, develop four-card carousel copy, and complete the brief, copy, and visual review checkpoints.

The original rendering pipeline was blocked because the Python runtime was unavailable. I retrieved the official brand assets and fonts from GitHub and reproduced the Python-based layouts using JavaScript to create an HTML carousel preview. During visual review, I identified text overflow on page 1 and excessive numerical elements on page 3. I addressed these by reflowing the cover headline, shortening a loop label, removing numbered timeline labels, and removing the redundant milestone count. I then reviewed and approved the revised visual layout.

PNG and PDF generation and automated QA through the original Python pipeline remain unverified. The LinkedIn caption and final cross-document checks were not completed during this test.

## 2. Recommendations for improvement

- **Simplify environment setup:** Provide OS-specific installation and troubleshooting guides for Python and Playwright.
- **Support multiple execution environments:** Provide alternatives for GPT/Codex users alongside Claude users.
- **Enable browser-based previews:** Allow users to review content and provide visual feedback without additional software installation.
- **Improve layout flexibility:** Support automatic text wrapping and optional template elements based on project-specific content.
- **Optimize visual hierarchy:** Emphasize one primary message or key number per card to improve readability.

## 3. Overall assessment

The workflow provides a well-structured process covering project information extraction, content development, brand consistency, and QA. Lowering technical barriers and improving template flexibility could make it more accessible and adaptable across a wider range of projects.
