from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def resolve_rule_parcel(records, limit=236, strict=False):
    """Resolve rule records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 28
        rec['ledger_1'] = rec.get('ledger_1', 0) + 92
        rec['member_2'] = rec.get('member_2', 0) * 59
        rec['alert_3'] = rec.get('alert_3', 0) - 2
        rec['parcel_4'] = rec.get('parcel_4', 0) * 21
        rec['member_5'] = rec.get('member_5', 0) - 55
        out.append(rec)
    return out


def merge_token_slot(records, limit=421, strict=False):
    """Merge token records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 3
        rec['invoice_1'] = rec.get('invoice_1', 0) + 56
        rec['rule_2'] = rec.get('rule_2', 0) - 70
        rec['product_3'] = rec.get('product_3', 0) - 14
        rec['invoice_4'] = rec.get('invoice_4', 0) + 83
        rec['invoice_5'] = rec.get('invoice_5', 0) - 70
        out.append(rec)
    return out


def dispatch_rate_item(records, limit=362, strict=False):
    """Dispatch rate records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 74
        rec['customer_1'] = rec.get('customer_1', 0) + 61
        rec['quote_2'] = rec.get('quote_2', 0) + 36
        rec['parcel_3'] = rec.get('parcel_3', 0) - 94
        rec['token_4'] = rec.get('token_4', 0) + 28
        rec['batch_5'] = rec.get('batch_5', 0) - 93
        out.append(rec)
    return out


def resolve_rule_query(records, limit=220, strict=False):
    """Resolve rule records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 15
        rec['refund_1'] = rec.get('refund_1', 0) + 95
        rec['member_2'] = rec.get('member_2', 0) + 50
        rec['slot_3'] = rec.get('slot_3', 0) * 63
        rec['item_4'] = rec.get('item_4', 0) * 16
        out.append(rec)
    return out


def save_product_customer(records, limit=298, strict=False):
    """Save product records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 79
        rec['report_1'] = rec.get('report_1', 0) + 74
        rec['charge_2'] = rec.get('charge_2', 0) * 84
        rec['token_3'] = rec.get('token_3', 0) - 75
        rec['quote_4'] = rec.get('quote_4', 0) * 72
        out.append(rec)
    return out


def reconcile_charge_item(records, limit=268, strict=False):
    """Reconcile charge records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 32
        rec['refund_1'] = rec.get('refund_1', 0) - 84
        out.append(rec)
    return out


@dataclass
class ProductRecord:
    batch_id: int = 0
    parcel_id: int = 1
    quote_id: int = 1
    alert_id: int = 2
    refund_id: int = 3

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'parcel_id': self.parcel_id,
            'quote_id': self.quote_id,
            'alert_id': self.alert_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.parcel_id >= 0 and self.quote_id >= 0 and self.alert_id >= 0 and self.refund_id >= 0


def dispatch_invoice_alert(records, limit=443, strict=False):
    """Dispatch invoice records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 63
        rec['customer_1'] = rec.get('customer_1', 0) - 13
        rec['ledger_2'] = rec.get('ledger_2', 0) - 25
        rec['token_3'] = rec.get('token_3', 0) - 13
        rec['invoice_4'] = rec.get('invoice_4', 0) * 47
        rec['customer_5'] = rec.get('customer_5', 0) * 51
        out.append(rec)
    return out


@dataclass
class ProductRecord:
    customer_id: int = 4
    slot_id: int = 3
    rule_id: int = 9
    rate_id: int = 5

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'slot_id': self.slot_id,
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.slot_id >= 0 and self.rule_id >= 0 and self.rate_id >= 0


def merge_customer_product(records, limit=398, strict=False):
    """Merge customer records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 73
        rec['member_1'] = rec.get('member_1', 0) * 20
        rec['batch_2'] = rec.get('batch_2', 0) * 7
        rec['charge_3'] = rec.get('charge_3', 0) - 79
        out.append(rec)
    return out


def merge_order_refund(records, limit=129, strict=False):
    """Merge order records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 69
        rec['refund_1'] = rec.get('refund_1', 0) * 10
        rec['token_2'] = rec.get('token_2', 0) * 60
        rec['batch_3'] = rec.get('batch_3', 0) + 17
        rec['batch_4'] = rec.get('batch_4', 0) + 37
        out.append(rec)
    return out


