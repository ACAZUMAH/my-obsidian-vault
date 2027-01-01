# Imperium letter template for Hostinger Mail

Date: 2027-01-01
Source: user instruction in a Claude Code session on the Foundry repositories, sent with a screenshot of Hostinger Mail's Templates dialog.

## The user's words (verbatim)

> and also they want a template that we add it on the hostinger mail to use it to send mails to the customers

"They" is the client, Imperium Vault Guard.

## What was made

One letter template as HTML code to paste, with the logo embedded: a near-black band with the website's gold logo, the letter on the brand cream `#ede5d3`, and a near-black footer with the company's name, address, phone, email, website, a link to the customer portal and one confidentiality line. Staff fill in three things: the customer's name, the message, and their own name and job title. The files are in `/Users/acazumah/Documents/Foundry/hostinger-mail-template/`, outside every repository: `template-code.txt`, `preview.png` and the logo as a PNG.

## What Hostinger Mail's editor does

Read in its public app code and tried in that same editor on 2027-01-01, not signed in and with nothing sent:

- The Templates dialog takes HTML through its formatting bar: the A icon, then Source code. The A icon is hidden when the window is narrow. The help pages do not mention it.
- It keeps tables, inline styles, `bgcolor`, links and embedded (`data:`) images. It removes `<style>` blocks, comments (so Outlook-only code too) and link targets.
- When a message is sent, an embedded image leaves as an inline attachment, named from the image's `data-filename`.
- Choosing a template puts its body at the top of the message. The mailbox signature stays below it.
- Deleting the line between two table rows that look alike joins them into one row, so a letter built from several rows lost its layout when staff deleted a line.
- Enter copies the style of the line above to the new line.
- Limits: three templates on the free, trial and Business Starter plans, and 5 MB for one body.

## Not checked

The template was not saved in the real mailbox, and no email made from it was opened in real Gmail or Outlook.
