#!/usr/bin/env python3
"""
Enhanced BugLoc Multi-Agent System
Main entry point for the enhanced bug localization framework
"""

import asyncio
import logging
import sys
from pathlib import Path
from typing import Dict, Any

from .enhanced_graph import EnhancedWorkflowManager
from .enhanced_agents import EnhancedState

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('bugloc_workflow.log')
    ]
)

logger = logging.getLogger("main")

async def run_enhanced_workflow(project_dir: str, output_file: str = None) -> Dict[str, Any]:
    """
    Run the enhanced multi-agent bug localization workflow
    
    Args:
        project_dir: Path to the project to analyze
        output_file: Optional file to save results
    
    Returns:
        Dictionary containing workflow results
    """
    try:
        # Initialize workflow manager
        workflow_manager = EnhancedWorkflowManager()
        
        # Create initial state
        initial_state: EnhancedState = {
            "project_dir": project_dir,
            "project_name": Path(project_dir).name,
            "language": "python"
        }
        
        logger.info(f"Starting enhanced workflow for project: {project_dir}")
        
        # Execute workflow
        result = await workflow_manager.execute_workflow(initial_state)
        
        # Export results if output file specified
        if output_file:
            workflow_manager.export_workflow_results(result, output_file)
            logger.info(f"Results exported to: {output_file}")
        
        # Print summary
        print_workflow_summary(result)
        
        return result
        
    except Exception as e:
        logger.error(f"Workflow execution failed: {e}")
        raise

def print_workflow_summary(result: Dict[str, Any]):
    """Print a summary of the workflow results"""
    print("\n" + "="*60)
    print("ENHANCED BUGLOC WORKFLOW SUMMARY")
    print("="*60)
    
    # Agent status
    agent_results = result.get("agent_results", {})
    print(f"\nAgent Execution Status:")
    for agent_name, agent_result in agent_results.items():
        status = agent_result.status.value
        confidence = agent_result.confidence
        exec_time = agent_result.execution_time
        print(f"  {agent_name:20} | {status:10} | Confidence: {confidence:.2f} | Time: {exec_time:.2f}s")
    
    # Suspicious lines
    ranked_lines = result.get("ranked_suspicious_lines", [])
    print(f"\nSuspicious Lines Found: {len(ranked_lines)}")
    
    if ranked_lines:
        print("\nTop 10 Most Suspicious Lines:")
        print("-" * 80)
        print(f"{'Rank':<4} {'File':<25} {'Line':<6} {'Score':<8} {'Reasons'}")
        print("-" * 80)
        
        for i, (file_path, line_num, score, reasons) in enumerate(ranked_lines[:10], 1):
            file_name = file_path.split("/")[-1] if "/" in file_path else file_path
            reason_str = ", ".join(reasons[:2])  # Show first 2 reasons
            print(f"{i:<4} {file_name:<25} {line_num:<6} {score:<8.3f} {reason_str}")
    
    # Recommendations
    recommendations = result.get("recommendations", [])
    if recommendations:
        print(f"\nRecommendations ({len(recommendations)}):")
        for i, rec in enumerate(recommendations, 1):
            print(f"  {i}. {rec}")
    
    print("\n" + "="*60)

async def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Enhanced BugLoc Multi-Agent System")
    parser.add_argument("project_dir", help="Path to the project to analyze")
    parser.add_argument("-o", "--output", help="Output file for results")
    parser.add_argument("-v", "--verbose", action="store_true", help="Verbose logging")
    
    args = parser.parse_args()
    
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    # Validate project directory
    project_path = Path(args.project_dir)
    if not project_path.exists():
        print(f"Error: Project directory '{args.project_dir}' does not exist")
        sys.exit(1)
    
    try:
        # Run the enhanced workflow
        result = await run_enhanced_workflow(args.project_dir, args.output)
        
        print("\nEnhanced BugLoc workflow completed successfully!")
        
    except KeyboardInterrupt:
        print("\nWorkflow interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\nWorkflow failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())
