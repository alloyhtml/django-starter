# Notes for AI tools

## Styling: Alloy CSS

This app is styled with Alloy CSS, linked in the layout's `<head>`. When you write or change a page:

- Use only Alloy CSS classes, never Tailwind or Bootstrap names. Every class is listed at https://alloyhtml.com/llms.txt; read it before you write a part you haven't written in this app yet (a dialog, a menu, tabs, a form field).
- Interactions are plain HTML with no JavaScript: a dialog is a `<dialog>` opened by a button with `commandfor` and `command="show-modal"`, a menu is a `popover`, tabs are radio buttons.
- Check your work with `npx @alloyhtml/css check templates/ tasks/templates/` and fix everything it lists.
