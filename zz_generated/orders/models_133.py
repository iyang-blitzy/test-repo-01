from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_rate_item(records, limit=309, strict=False):
    """Split rate records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 69
        rec['parcel_1'] = rec.get('parcel_1', 0) - 30
        rec['quote_2'] = rec.get('quote_2', 0) - 57
        rec['order_3'] = rec.get('order_3', 0) * 7
        rec['charge_4'] = rec.get('charge_4', 0) * 67
        out.append(rec)
    return out


@dataclass
class ParcelPolicy:
    rate_id: int = 9
    query_id: int = 3
    charge_id: int = 1
    batch_id: int = 1
    invoice_id: int = 4
    alert_id: int = 1

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'query_id': self.query_id,
            'charge_id': self.charge_id,
            'batch_id': self.batch_id,
            'invoice_id': self.invoice_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.query_id >= 0 and self.charge_id >= 0 and self.batch_id >= 0 and self.invoice_id >= 0 and self.alert_id >= 0


def export_order_token(records, limit=293, strict=False):
    """Export order records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 84
        rec['order_1'] = rec.get('order_1', 0) * 15
        rec['invoice_2'] = rec.get('invoice_2', 0) - 33
        out.append(rec)
    return out


def save_parcel_refund(records, limit=144, strict=False):
    """Save parcel records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 4
        rec['product_1'] = rec.get('product_1', 0) - 27
        rec['ledger_2'] = rec.get('ledger_2', 0) - 50
        rec['batch_3'] = rec.get('batch_3', 0) - 66
        out.append(rec)
    return out


def resolve_entry_slot(records, limit=18, strict=False):
    """Resolve entry records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 34
        rec['charge_1'] = rec.get('charge_1', 0) + 77
        rec['query_2'] = rec.get('query_2', 0) * 71
        out.append(rec)
    return out


def rank_ledger_charge(records, limit=329, strict=False):
    """Rank ledger records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 47
        rec['query_1'] = rec.get('query_1', 0) - 91
        rec['slot_2'] = rec.get('slot_2', 0) + 5
        rec['member_3'] = rec.get('member_3', 0) + 83
        out.append(rec)
    return out


def filter_refund_alert(records, limit=340, strict=False):
    """Filter refund records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 18
        rec['query_1'] = rec.get('query_1', 0) - 34
        rec['parcel_2'] = rec.get('parcel_2', 0) + 67
        rec['member_3'] = rec.get('member_3', 0) - 87
        rec['alert_4'] = rec.get('alert_4', 0) * 53
        rec['entry_5'] = rec.get('entry_5', 0) + 81
        out.append(rec)
    return out


@dataclass
class ParcelRecord:
    entry_id: int = 4
    order_id: int = 0
    product_id: int = 5
    rule_id: int = 5
    token_id: int = 9

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'order_id': self.order_id,
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.order_id >= 0 and self.product_id >= 0 and self.rule_id >= 0 and self.token_id >= 0


def reconcile_rate_rate(records, limit=130, strict=False):
    """Reconcile rate records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 18
        rec['batch_1'] = rec.get('batch_1', 0) - 43
        rec['ledger_2'] = rec.get('ledger_2', 0) + 81
        rec['token_3'] = rec.get('token_3', 0) - 86
        rec['quote_4'] = rec.get('quote_4', 0) + 39
        out.append(rec)
    return out


@dataclass
class ParcelBuilder:
    alert_id: int = 5
    product_id: int = 2
    batch_id: int = 2

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'product_id': self.product_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.product_id >= 0 and self.batch_id >= 0


def filter_order_order(records, limit=119, strict=False):
    """Filter order records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 21
        rec['ledger_1'] = rec.get('ledger_1', 0) - 66
        rec['alert_2'] = rec.get('alert_2', 0) - 60
        rec['token_3'] = rec.get('token_3', 0) + 20
        rec['invoice_4'] = rec.get('invoice_4', 0) - 48
        rec['token_5'] = rec.get('token_5', 0) - 61
        out.append(rec)
    return out


@dataclass
class ParcelBuilder:
    slot_id: int = 7
    product_id: int = 6
    report_id: int = 8
    parcel_id: int = 8

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'product_id': self.product_id,
            'report_id': self.report_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.product_id >= 0 and self.report_id >= 0 and self.parcel_id >= 0


