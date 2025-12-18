import genesis as gs


def main():
    print("Hello from BDXsim!")

    gs.init(backend=gs.gpu)

    scene = gs.Scene(
        show_viewer = True,
        viewer_options = gs.options.ViewerOptions(
            res           = (1280, 960),
            camera_pos    = (3.5, 0.0, 2.5),
            camera_lookat = (0.0, 0.0, 0.5),
            camera_fov    = 40,
            max_FPS       = 60,
        ),
        vis_options = gs.options.VisOptions(
            show_world_frame = False,
            world_frame_size = 1.0,
            show_link_frame  = False,
            show_cameras     = False,
            plane_reflection = True,
            ambient_light    = (0.1, 0.1, 0.1),
        ),
        renderer=gs.renderers.Rasterizer(),
    )

    plane = scene.add_entity(
        gs.morphs.Plane(),
    )

    bdxrobot = scene.add_entity(
    gs.morphs.URDF(file='assets/go_bdx.urdf', fixed=False),)

    cam = scene.add_camera(
        res    = (640, 480),
        pos    = (3.5, 0.0, 2.5),
        lookat = (0, 0, 0.5),
        fov    = 30,
        GUI    = False,
    )

    scene.build()


    import numpy as np
    joint_names = ['left_hip_yaw', 'left_hip_roll', 
                   'left_hip_pitch', 'left_knee', 'left_ankle', 
                   'right_hip_yaw', 'right_hip_roll', 'right_hip_pitch', 
                   'right_knee', 'right_ankle', 'neck_pitch', 'head_pitch', 
                   'head_yaw', 'head_roll', 'left_antenna', 'right_antenna']

    dofs_idx = [bdxrobot.get_joint(name).dofs_idx_local for name in joint_names]
    dofs_idx = [i[0] for i in dofs_idx]  # Flatten list

    print(f"DOF indices: {dofs_idx}")

    position = np.zeros((len(dofs_idx),), dtype=np.float32)
    
    while True:
        bdxrobot.control_dofs_position(
            position,
            dofs_idx,
        )
        scene.step()



if __name__ == "__main__":
    main()
