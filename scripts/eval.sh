#!/bin/bash
#SBATCH --job-name=eval_job_yt
#SBATCH --nodes=1
#SBATCH --gpus=1
#SBATCH --ntasks-per-node=1
#SBATCH --output=slurm/eval/%j.out

# This will run inference and save the predictions of video files on "results/VidScam/outputs" folder
# Change video_root to the path of donwloaded videos
python llava/eval/infer.py \
    --model_base lmms-lab/LLaVA-Video-7B-Qwen2 \
    --model_path work_dirs/VidScamNet \
    --data_path DATA/eval_data_VidScam.json \
    --video_root "VidSca/Videos" \
    --results_dir results/VidScam \
    --use_time_ins \
    --max_frames_num 64



# This will get the outputs from "results/VidScam/outputs" folder, calculate evaluation metrics, and save the results in results/VidScam/outputs/results.json
python llava/eval/calc_results.py \
    --results_dir results/VidScam