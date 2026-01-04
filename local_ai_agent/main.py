# main.py
import argparse

from services.paper_manager import PaperManager
from services.image_manager import ImageManager

def main():
    parser = argparse.ArgumentParser(description="Local Multimodal AI Agent")
    subparsers = parser.add_subparsers(dest="command")

    # 添加/分类论文
    add_paper_parser = subparsers.add_parser("add_paper", help="Add and classify a paper")
    add_paper_parser.add_argument("path", type=str, help="Path to the PDF file")

    # 搜索论文
    search_paper_parser = subparsers.add_parser("search_paper", help="Semantic paper search")
    search_paper_parser.add_argument("query", type=str, help="Natural language query")
    search_paper_parser.add_argument("--top_k", type=int, default=3, help="Number of results")
    search_paper_parser.add_argument("--files_only", action="store_true", help="Only print file paths")
    search_paper_parser.add_argument("--max_distance", type=float, default=None,
                                help="Optional: filter results by max distance (smaller is more similar)")

    # 以文搜图
    search_image_parser = subparsers.add_parser("search_image", help="Text-to-image search")
    search_image_parser.add_argument("query", type=str, help="Natural language query")
    search_image_parser.add_argument("--top_k", type=int, default=5, help="Number of results")
    # 可选：重建图片索引
    build_img_idx_parser = subparsers.add_parser("build_image_index", help="Index all local images")
    build_img_idx_parser.add_argument("--image_dir", type=str, default="./images")

    # 批量整理论文（一键整理）
    organize_parser = subparsers.add_parser("organize_papers", help="Batch organize all PDFs in a folder")
    organize_parser.add_argument("folder", type=str, help="Folder containing PDF files")


    args = parser.parse_args()

    if args.command == "add_paper":
        pm = PaperManager()
        new_path, topic = pm.add_paper(args.path)
        print(f"[OK] Paper added. Topic = {topic}, new path = {new_path}")

    # elif args.command == "search_paper":
    #     pm = PaperManager()
    #     hits = pm.search_paper(args.query, top_k=args.top_k)
    #     if args.files_only:
    #         for path, topic, dist in hits:
    #             print(path)   # 只输出路径，最符合“文件索引”
    #     else:
    #         print("Search results:")
    #         for path, topic, dist in hits:
    #             print(f"- {path}  (topic={topic}, distance={dist:.4f})")
    elif args.command == "search_paper":
        pm = PaperManager()
        hits = pm.search_paper(args.query, top_k=args.top_k)

        # 可选：按阈值过滤（distance 越小越相关）
        if args.max_distance is not None:
            hits = [(p, t, d) for (p, t, d) in hits if d <= args.max_distance]

        # 空结果提示，避免 files_only 时“啥也不显示”
        if not hits:
            print("[EMPTY] No matching papers found. Try increasing --top_k or removing/raising --max_distance.")
            return

        if args.files_only:
            for path, topic, dist in hits:
                print(path)
        else:
            print("Search results:")
            for path, topic, dist in hits:
                score = 1.0 / (1.0 + dist)  # 距离 -> 分数（越大越相关）
                print(f"- {path}  (topic={topic}, distance={dist:.4f}, score={score:.4f})")



    elif args.command == "search_image":
        im = ImageManager()
        # hits = im.search_image(args.query)
        hits = im.search_image(args.query, top_k=args.top_k)

        print("Image search results:")
        for path, dist in hits:
            print(f"- {path}  (distance={dist:.4f})")

    elif args.command == "build_image_index":
        im = ImageManager(image_base_dir=args.image_dir)
        im.build_index()
        print("[OK] Image index built.")
    
    elif args.command == "organize_papers":
        pm = PaperManager()
        results = pm.organize_papers(args.folder)
        print(f"[OK] Organized {len(results)} papers.")
        for old_path, new_path, topic in results:
            print(f"- {old_path} -> {new_path} (topic={topic})")


    else:
        parser.print_help()

if __name__ == "__main__":
    main()
