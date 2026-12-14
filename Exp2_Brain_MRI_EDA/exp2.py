import numpy as np
import nibabel as nib
import matplotlib.pyplot as plt
from ipywidgets import interact, IntSlider, ToggleButtons

# 1. Load the 4D MRI volume
image_obj = nib.load('BraTS-Data/imagesTr/BRATS_001.nii.gz')
image_data = image_obj.get_fdata()
height, width, depth, channels = image_data.shape
print(image_data.shape)          # (240, 240, 155, 4)

# 2. Show one random slice of one channel
i = np.random.randint(0, depth)
plt.imshow(image_data[:, :, i, 0], cmap='gray')
plt.title(f'Layer {i}, channel 0'); plt.axis('off')
plt.show()

# 3. Slider over layers
def explore_3dimage(layer):
    plt.figure(figsize=(8, 5))
    plt.imshow(image_data[:, :, layer, 2], cmap='gray')
    plt.title('Explore Layers of Brain MRI'); plt.axis('off')
    plt.show()
interact(explore_3dimage, layer=(0, depth - 1))

# 4. Load the labels
label_array = nib.load('BraTS-Data/labelsTr/BRATS_001.nii.gz').get_fdata()
print(label_array.shape, np.unique(label_array))   # (240, 240, 155) [0. 1. 2. 3.]
classes_dict = {'Normal': 0., 'Edema': 1., 'Non-enhancing tumor': 2., 'Enhancing tumor': 3.}

# 5. One mask per class for a single layer
layer = 55
fig, ax = plt.subplots(1, 4, figsize=(20, 5))
for k, (name, value) in enumerate(classes_dict.items()):
    mask = np.where(label_array[:, :, layer] == value, 255, 0)
    ax[k].imshow(mask)
    ax[k].set_title(f'Layer {layer}: {name}'); ax[k].axis('off')
plt.show()

# 6. Buttons (class) + slider (layer)
def plot_image(seg_class, layer):
    mask = np.where(label_array[:, :, layer] == classes_dict[seg_class], 255, 0)
    plt.figure(figsize=(8, 5))
    plt.imshow(mask, cmap='gray'); plt.axis('off')
    plt.show()
interact(plot_image,
         seg_class=ToggleButtons(options=list(classes_dict.keys()), description='Class:'),
         layer=IntSlider(min=0, max=154, continuous_update=False))
