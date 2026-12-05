# Week 10 · Alice's feedback on Maria's workflow

## 1. Workflow execution experience

I tested the Project Motion Generator using OpenLoop as our common test project in ChatGPT/Codex on Windows. I followed the PLAYBOOK to analyze project information, develop the creative concept, select wordplay, construct a storyboard, and complete human review checkpoints.

The rendering stage was blocked by missing dependencies, including npm and FFmpeg, GitHub network restrictions, and a PowerShell package installation error. I considered switching to Claude Code but continued using GPT because the same local rendering dependencies were required. To continue the evaluation, I prepared TypeScript implementation drafts, four static storyboard mockups, and a 30-second HTML animation prototype to review the visual storytelling and motion concepts. The final MP4 rendering and music integration through the original workflow engine remain unverified.

## 2. Recommendations for improvement

- **Provide OS-specific setup guides:** Include installation and troubleshooting instructions for Windows and macOS.
- **Support multiple execution environments:** Provide workflow guidance for GPT/Codex alongside Claude Code.
- **Simplify environment setup:** Introduce a script to install and verify required software and dependencies.
- **Separate creative planning from rendering:** Allow users to complete concept development and storyboard review without installing the full rendering environment.
- **Enable browser-based previews:** Allow users to review motion, transitions, and pacing before final video rendering.

## 3. Overall assessment

The workflow offers a well-structured creative process from content planning to motion implementation, with human review checkpoints that support quality control. Reducing the technical barriers to initial setup could make it more accessible and scalable, particularly for users without a development background.
