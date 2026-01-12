
import re

def parse_markdown(md_content):
    html_lines = []
    lines = md_content.split('\n')
    in_list = False
    
    for line in lines:
        line = line.strip()
        
        # Headers
        if line.startswith('## '):
            html_lines.append(f'<section class="tip-section"><h2>{line[3:]}</h2>')
        elif line.startswith('### '):
            html_lines.append(f'<h3>{line[4:]}</h3>')
        elif line.startswith('# '):
            html_lines.append(f'<header class="main-header"><h1>{line[2:]}</h1></header>')
            
        # Blockquotes (Captions/Analogies)
        elif line.startswith('> '):
            content = line[2:]
            # Bold inside blockquote
            content = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', content)
            html_lines.append(f'<blockquote>{content}</blockquote>')
            
        # Lists
        elif line.startswith('* '):
            if not in_list:
                html_lines.append('<ul>')
                in_list = True
            content = line[2:]
            content = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', content)
            html_lines.append(f'<li>{content}</li>')
        
        # Details/Summary (Pass through but handle end of list)
        elif line.startswith('<details'):
            if in_list:
                html_lines.append('</ul>')
                in_list = False
            html_lines.append(line)
        elif line.startswith('</details>'):
            html_lines.append(line)
            
        # Standard paragraphs (if not empty and not matched above)
        elif line:
            if in_list: # List ended by non-list line
                html_lines.append('</ul>')
                in_list = False
            
            # Bold replacement
            content = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', line)
            
            # Close section if it looks like a separator, but we used sections above
            if line == '---':
                html_lines.append('</section>') # Close previous tip section
            else:
                html_lines.append(f'<p>{content}</p>')
        
        else: # Empty line
            if in_list:
                html_lines.append('</ul>')
                in_list = False

    if in_list:
        html_lines.append('</ul>')
        
    # Close final section if open
    html_lines.append('</section>')
    
    return '\n'.join(html_lines)

with open('7_best_serve_tips.md', 'r') as f:
    md = f.read()

html = parse_markdown(md)

# Wrap in basic boilerplate for now to check
print(html)
