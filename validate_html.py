#!/usr/bin/env python3
"""
Wellness Check - HTML Validation Script
Check for common HTML issues in templates
"""

import os
import re
from pathlib import Path

def print_header(title):
    print(f"\n{'='*60}")
    print(f"🔍 {title}")
    print(f"{'='*60}")

def print_success(message):
    print(f"✅ {message}")

def print_error(message):
    print(f"❌ {message}")

def print_warning(message):
    print(f"⚠️  {message}")

def print_info(message):
    print(f"ℹ️  {message}")

def validate_html_file(file_path):
    """Validate a single HTML file"""
    print(f"\nChecking: {file_path}")
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print_error(f"Could not read file: {e}")
        return False
    
    issues = []
    
    # Check for common HTML issues
    checks = [
        # Missing alt attributes
        (r'<img[^>]*?(?<!alt=)[^>]*?>', 'Missing alt attribute on img tag'),
        
        # Missing aria-labels on buttons
        (r'<button[^>]*?(?<!aria-label=)[^>]*?>', 'Missing aria-label on button tag'),
        
        # Unclosed tags (basic check)
        (r'<([a-z][a-z0-9]*)[^>]*>(?!.*</\1>)', 'Potentially unclosed tag'),
        
        # Missing form labels
        (r'<input[^>]*id=(["\'])([^"\']+)\1[^>]*>(?!.*<label[^>]*for=\1\2\1)', 'Input without associated label'),
        
        # Missing required attributes
        (r'<input[^>]*required[^>]*>(?!.*aria-required)', 'Required input without aria-required'),
        
        # Accessibility issues
        (r'<div[^>]*role=(["\'])button\1[^>]*>(?!.*tabindex)', 'Button role without tabindex'),
        
        # Bootstrap issues
        (r'class=(["\'])[^"\']*btn[^"\']*\1[^>]*>(?!.*type=)', 'Button without type attribute'),
    ]
    
    for pattern, description in checks:
        matches = re.finditer(pattern, content, re.IGNORECASE)
        for match in matches:
            line_num = content[:match.start()].count('\n') + 1
            issues.append(f"Line {line_num}: {description}")
    
    # Check for template syntax issues
    template_checks = [
        (r'{{[^}]*$', 'Unclosed Jinja2 template variable'),
        (r'{%[^%]*$', 'Unclosed Jinja2 template tag'),
        (r'{{[^}]*}}[^}]*}}', 'Nested template variables'),
    ]
    
    for pattern, description in template_checks:
        if re.search(pattern, content, re.MULTILINE):
            issues.append(description)
    
    # Check for missing closing tags
    open_tags = re.findall(r'<([a-z][a-z0-9]*)[^>]*>', content, re.IGNORECASE)
    close_tags = re.findall(r'</([a-z][a-z0-9]*)>', content, re.IGNORECASE)
    
    # Simple tag balance check
    for tag in set(open_tags):
        if tag.lower() not in ['img', 'br', 'hr', 'input', 'meta', 'link']:  # Self-closing tags
            open_count = open_tags.count(tag)
            close_count = close_tags.count(tag)
            if open_count != close_count:
                issues.append(f"Unbalanced {tag} tags: {open_count} open, {close_count} close")
    
    if issues:
        print_warning(f"Found {len(issues)} potential issues:")
        for issue in issues[:10]:  # Limit to first 10 issues
            print(f"  • {issue}")
        if len(issues) > 10:
            print(f"  ... and {len(issues) - 10} more issues")
        return False
    else:
        print_success("No obvious HTML issues found")
        return True

def validate_templates_directory():
    """Validate all HTML templates in the frontend/templates directory"""
    print_header("HTML Template Validation")
    
    templates_dir = Path("frontend/templates")
    if not templates_dir.exists():
        print_error("Templates directory not found")
        return False
    
    html_files = list(templates_dir.glob("*.html"))
    if not html_files:
        print_error("No HTML files found in templates directory")
        return False
    
    print_info(f"Found {len(html_files)} HTML files to validate")
    
    results = []
    for html_file in html_files:
        result = validate_html_file(html_file)
        results.append((html_file.name, result))
    
    # Summary
    print_header("Validation Summary")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    print(f"Files passed: {passed}/{total}")
    
    if passed == total:
        print_success("🎉 All HTML files passed validation!")
    else:
        print_warning("⚠️  Some files have potential issues")
        
        failed_files = [name for name, result in results if not result]
        print("\nFiles with issues:")
        for file in failed_files:
            print(f"  ❌ {file}")
    
    return passed == total

def check_css_consistency():
    """Check for CSS class consistency"""
    print_header("CSS Class Consistency Check")
    
    templates_dir = Path("frontend/templates")
    css_file = Path("frontend/static/css/custom.css")
    
    if not css_file.exists():
        print_error("Custom CSS file not found")
        return False
    
    # Read CSS file
    try:
        with open(css_file, 'r', encoding='utf-8') as f:
            css_content = f.read()
    except Exception as e:
        print_error(f"Could not read CSS file: {e}")
        return False
    
    # Extract CSS classes
    css_classes = set(re.findall(r'\.([a-zA-Z][a-zA-Z0-9_-]*)\s*{', css_content))
    
    # Check HTML files for used classes
    used_classes = set()
    html_files = list(templates_dir.glob("*.html"))
    
    for html_file in html_files:
        try:
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
                classes = re.findall(r'class=(["\'])([^"\']*)\1', content)
                for _, class_list in classes:
                    used_classes.update(class_list.split())
        except Exception as e:
            print_warning(f"Could not read {html_file}: {e}")
    
    # Find unused CSS classes
    unused_classes = css_classes - used_classes
    missing_classes = used_classes - css_classes
    
    if unused_classes:
        print_warning(f"Found {len(unused_classes)} potentially unused CSS classes:")
        for cls in sorted(list(unused_classes))[:10]:
            print(f"  • {cls}")
        if len(unused_classes) > 10:
            print(f"  ... and {len(unused_classes) - 10} more")
    
    if missing_classes:
        print_warning(f"Found {len(missing_classes)} potentially missing CSS classes:")
        for cls in sorted(list(missing_classes))[:10]:
            print(f"  • {cls}")
        if len(missing_classes) > 10:
            print(f"  ... and {len(missing_classes) - 10} more")
    
    if not unused_classes and not missing_classes:
        print_success("CSS class usage is consistent")
        return True
    else:
        return False

def main():
    """Run all validation checks"""
    print("🔍 Wellness Check - HTML Validation")
    print("Checking for common HTML issues and inconsistencies")
    
    # Check if we're in the right directory
    if not os.path.exists("frontend"):
        print_error("Frontend directory not found. Please run this script from the project root.")
        return
    
    # Run validations
    html_valid = validate_templates_directory()
    css_valid = check_css_consistency()
    
    # Final summary
    print_header("Final Validation Summary")
    
    if html_valid and css_valid:
        print_success("🎉 All validations passed! Your frontend is well-structured.")
    else:
        print_warning("⚠️  Some validation issues were found. Please review the warnings above.")
    
    print("\n" + "="*60)
    print("🔍 HTML validation complete!")

if __name__ == '__main__':
    main()
