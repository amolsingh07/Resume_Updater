import fitz  # PyMuPDF
import os

def update_resume(input_path, output_path, new_experience, skill_to_replace, new_skill, new_cert):
    """
    Edits a PDF by 'shifting' existing content down to make room for new text.
    Preserves layout by treating the shifted content as an image snapshot.
    """
    try:
        doc = fitz.open(input_path)
        page = doc[0]  # We edit the first page
        page_rect = page.rect
        
        print(f"Processing: {os.path.basename(input_path)}")

        # ---------------------------------------------------------
        # 1. MODIFY SKILL (Simple Find & Replace)
        # ---------------------------------------------------------
        # We search for the skill text, cover it with a white box, and write new text.
        skill_instances = page.search_for(skill_to_replace)
        if skill_instances:
            for rect in skill_instances:
                # Whiteout existing text
                page.draw_rect(rect, color=(1, 1, 1), fill=(1, 1, 1), overlay=True)
                # Write new text (slightly adjusted Y for alignment)
                page.insert_text((rect.x0, rect.y1 - 2), new_skill, fontsize=9, color=(0, 0, 0))
            print(f"  [✓] Modified Skill: '{skill_to_replace}' -> '{new_skill}'")
        else:
            print(f"  [!] Warning: Could not find skill '{skill_to_replace}'")

        # ---------------------------------------------------------
        # 2. ADD EXPERIENCE (The Shift & Stitch Logic)
        # ---------------------------------------------------------
        # We search for the "Experience" header to know where to insert.
        keywords = ["Experience", "Work History", "Employment", "Professional History", "WORK EXPERIENCE"]
        insert_y = -1
        
        for kw in keywords:
            found = page.search_for(kw)
            if found:
                # Insertion point is 15 pixels below the header
                insert_y = found[0].y1 + 15
                print(f"  [✓] Found insertion point at Y={insert_y} (Keyword: '{kw}')")
                break
        
        if insert_y > 0:
            # STEP A: Snapshot the content BELOW the insertion point
            # This captures all layout, fonts, and icons as an image.
            bottom_area = fitz.Rect(0, insert_y, page_rect.width, page_rect.height)
            bottom_pixmap = page.get_pixmap(clip=bottom_area, matrix=fitz.Matrix(2, 2)) # 2x zoom for quality
            
            # STEP B: Clear the area (Whiteout)
            page.draw_rect(bottom_area, color=(1, 1, 1), fill=(1, 1, 1), overlay=True)
            
            # STEP C: Insert the new text
            # Calculate how much height the new text needs
            text_lines = new_experience.split('\n')
            needed_height = len(text_lines) * 14 + 30 # Approx 14pts per line + padding
            
            insert_rect = fitz.Rect(50, insert_y, page_rect.width - 50, insert_y + needed_height)
            
            page.insert_textbox(
                insert_rect, 
                new_experience, 
                fontsize=11, 
                fontname="helv", 
                align=0 # Left aligned
            )
            
            # STEP D: Paste the Snapshot (Shifted Down)
            new_content_start_y = insert_y + needed_height
            remaining_space = page_rect.height - new_content_start_y
            
            # Does the old content fit in the remaining space?
            if bottom_area.height <= remaining_space:
                # YES: Paste it on the same page
                target_rect = fitz.Rect(0, new_content_start_y, page_rect.width, new_content_start_y + bottom_area.height)
                page.insert_image(target_rect, pixmap=bottom_pixmap)
                print("  [✓] Layout shifted down (Same Page).")
            else:
                # NO: Create a new page and paste it there
                print("  [✓] Content overflow. Creating Page 2.")
                page2 = doc.new_page(width=page_rect.width, height=page_rect.height)
                
                # Paste at the top of Page 2 (with 50px top margin)
                target_rect = fitz.Rect(0, 50, page_rect.width, 50 + bottom_area.height)
                page2.insert_image(target_rect, pixmap=bottom_pixmap)

        # ---------------------------------------------------------
        # 3. ADD CERTIFICATION (Append to end)
        # ---------------------------------------------------------
        last_page = doc[-1]
        cert_text = f"NEW CERTIFICATION: {new_cert}"
        # Add to bottom left of the last page
        last_page.insert_text(
            (50, last_page.rect.height - 30), 
            cert_text, 
            fontsize=10, 
            fontname="helv-bo", 
            color=(0, 0, 0.5)
        )
        print(f"  [✓] Added Certification: {new_cert}")

        doc.save(output_path)
        print(f"  [💾] Saved to {output_path}\n")

    except Exception as e:
        print(f"  [X] Error processing {input_path}: {e}\n")

# --- CONFIGURATION ---
# The text to insert (Meeting the 5+ lines requirement)
new_experience_entry = """Senior Software Engineer - TechNova Solutions (2024-Present)
• Spearheaded the migration of legacy monolithic applications to microservices.
• Reduced system latency by 40% through database optimization.
• Mentored a team of 4 junior developers, conducting code reviews.
• Automating deployment pipelines using Docker and Jenkins.
• Collaborated with product managers to define roadmap."""

# Specific edits for each file
edits_map = [
    ("resume1.pdf", "Java", "Python"),
    ("resume2.pdf", "Leadership", "Agile Mgmt"),
    ("resume3.pdf", "Photoshop", "Figma"),
    ("resume4.pdf", "Excel", "Tableau"),
    ("resume5.pdf", "C++", "Rust")
]

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    if not os.path.exists("output_resumes"):
        os.makedirs("output_resumes")

    for filename, old_skill, new_skill in edits_map:
        input_file = os.path.join("input_resumes", filename)
        output_file = os.path.join("output_resumes", f"Updated_{filename}")
        
        if os.path.exists(input_file):
            update_resume(
                input_file, 
                output_file, 
                new_experience_entry, 
                old_skill, 
                new_skill, 
                "AWS Certified Solutions Architect"
            )
        else:
            print(f"Skipping {filename} (File not found in input_resumes folder)")