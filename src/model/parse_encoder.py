def _get_ptv3obj_class():
    from .pointcept.models.PTv3Object import PointTransformerV3Object
    return PointTransformerV3Object


def _get_michelangelo_class():
    from .michelangelo.get_model import AlignedShapeLatentPerceiver
    return AlignedShapeLatentPerceiver


def _get_michelangelo_encoder_class():
    from .michelangelo.get_model import ShapeAsLatentPerceiverEncoder
    return ShapeAsLatentPerceiverEncoder


MAP_MESH_ENCODER_GETTERS = {
    'ptv3obj': _get_ptv3obj_class,
    'michelangelo': _get_michelangelo_class,
    'michelangelo_encoder': _get_michelangelo_encoder_class,
}


class _MAP_MESH_ENCODER:
    @property
    def ptv3obj(self):
        return _get_ptv3obj_class()

    @property
    def michelangelo(self):
        return _get_michelangelo_class()

    @property
    def michelangelo_encoder(self):
        return _get_michelangelo_encoder_class()


MAP_MESH_ENCODER = _MAP_MESH_ENCODER()


def get_mesh_encoder(**kwargs):
    __target__ = kwargs['__target__']
    del kwargs['__target__']

    if __target__ == 'ptv3obj':
        from .pointcept.models.PTv3Object import get_encoder as get_encoder_ptv3obj
        return get_encoder_ptv3obj(**kwargs)
    elif __target__ == 'michelangelo':
        from .michelangelo.get_model import get_encoder as get_encoder_michelangelo
        return get_encoder_michelangelo(**kwargs)
    elif __target__ == 'michelangelo_encoder':
        from .michelangelo.get_model import get_encoder_simplified as get_encoder_michelangelo_encoder
        return get_encoder_michelangelo_encoder(**kwargs)
    else:
        raise ValueError(f"expect: [ptv3obj,michelangelo,michelangelo_encoder], found: {__target__}")